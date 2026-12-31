import argparse
from pathlib import Path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="samjhoai")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("chat", help="talk to the agent in the terminal")
    p = sub.add_parser("serve", help="web chat on 127.0.0.1")
    p.add_argument("--port", type=int, default=8001)
    p = sub.add_parser("eval", help="run the experiments")
    p.add_argument("--seeds", type=int, default=20)
    args = parser.parse_args(argv)

    if args.command == "eval":
        from .evaluate import run

        print(run(Path("results"), args.seeds))
    elif args.command == "chat":
        from .shop import Shop

        shop = Shop()
        print("Synthetic shop. Orders 1001-1003. Empty line to quit.")
        while True:
            try:
                message = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not message:
                break
            print(shop.handle(message)["reply"])
    else:
        import uvicorn

        from .web import create_app

        app = create_app()
        url = f"http://127.0.0.1:{args.port}"
        print(f"chat: {url}/  staff: {url}/staff?key={app.state.token}")
        uvicorn.run(app, host="127.0.0.1", port=args.port, access_log=False)


if __name__ == "__main__":
    main()
