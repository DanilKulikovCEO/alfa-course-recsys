"""Print the offline benchmark as JSON without starting the API server."""

from backend.app.services.recsys import recsys_pipeline


def main() -> None:
    print(recsys_pipeline.run_benchmark().model_dump_json(indent=2))


if __name__ == "__main__":
    main()
