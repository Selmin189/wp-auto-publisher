import argparse
import sys

from app.config import Config
from app.database import Database
from app.logger import setup_logger
from app.publisher import ArticlePublisher
from app.scheduler import PublishScheduler
from app.web import create_app


def build_services():
    config = Config()
    logger = setup_logger(level=config.log_level)
    db = Database(config.database_path)
    publisher = ArticlePublisher(config=config, db=db, logger=logger)
    scheduler = PublishScheduler(config=config, db=db, publisher=publisher, logger=logger)
    return config, logger, db, publisher, scheduler


def main():
    parser = argparse.ArgumentParser(
        description="WordPress Auto Publisher — automatsko objavljivanje članaka"
    )
    parser.add_argument(
        "--no-scheduler",
        action="store_true",
        help="Pokreni samo Web UI bez automatskog rasporeda u pozadini",
    )
    parser.add_argument(
        "--publish-one",
        action="store_true",
        help="Objavi jedan sledeći članak iz reda i izađi (CLI režim)",
    )
    parser.add_argument(
        "--test-wp",
        action="store_true",
        help="Proveri konekciju ka WordPress REST API-ju i izađi",
    )
    args = parser.parse_args()

    config, logger, db, publisher, scheduler = build_services()
    db.cleanup_old_logs(keep_last=500)

    if args.test_wp:
        ok, msg = publisher.wp_client.test_connection()
        print(msg)
        sys.exit(0 if ok else 1)

    if args.publish_one:
        result = publisher.publish_next()
        print(result)
        sys.exit(0)

    if not args.no_scheduler:
        enabled = db.get_setting("scheduler_enabled", "1")
        if enabled == "1":
            scheduler.start()

    app = create_app(config, db, publisher, scheduler)
    logger.info(f"Web interfejs dostupan na http://{config.web_host}:{config.web_port}")
    try:
        app.run(host=config.web_host, port=config.web_port, debug=False, use_reloader=False)
    finally:
        scheduler.stop()


if __name__ == "__main__":
    main()
