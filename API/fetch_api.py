#!/usr/bin/env python3
"""Fetch this assignment's public GitHub and JSONPlaceholder API responses.

By default, output files are written beside this script. Existing files are
left untouched unless --force is supplied.
"""

import argparse
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


GITHUB_URL = "https://api.github.com/users/Vivek-18-10"
POSTS_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_json(url: str, timeout: int):
    """Request a JSON resource and return its decoded value."""
    request = Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "DeveloperPortfolio-assignment"},
    )

    with urlopen(request, timeout=timeout) as response:
        if response.status != 200:
            raise ValueError(f"Request returned HTTP {response.status}: {url}")
        return json.loads(response.read().decode("utf-8"))


def validate_responses(profile, posts) -> None:
    """Check the fields this assignment expects before saving anything."""
    if not isinstance(profile, dict) or profile.get("login") != "Vivek-18-10":
        raise ValueError("The GitHub response is not the expected Vivek-18-10 profile.")

    required_profile_fields = ("name", "public_repos", "followers", "created_at")
    missing_fields = [key for key in required_profile_fields if key not in profile]
    if missing_fields:
        raise ValueError(f"GitHub response is missing fields: {', '.join(missing_fields)}")

    if not isinstance(posts, list):
        raise ValueError("The JSONPlaceholder response must be a list of posts.")

    for index, post in enumerate(posts, start=1):
        if not isinstance(post, dict) or not all(key in post for key in ("id", "title", "body")):
            raise ValueError(f"Post {index} is missing an id, title, or body.")


def write_json(path: Path, data, force: bool) -> None:
    """Write readable JSON without replacing a file unless requested."""
    if path.exists() and not force:
        raise FileExistsError(f"Refusing to overwrite {path}. Re-run with --force to replace it.")

    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    default_output = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=default_output,
        help=f"directory for the JSON files (default: {default_output})",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=20,
        help="request timeout in seconds (default: 20)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace github_profile.json and sample_posts.json if they already exist",
    )
    args = parser.parse_args()

    output_files = (
        args.output_dir / "github_profile.json",
        args.output_dir / "sample_posts.json",
    )
    if not args.force:
        existing = [path.name for path in output_files if path.exists()]
        if existing:
            parser.error(
                "output already exists: "
                + ", ".join(existing)
                + ". Use --force only when you want to replace those files."
            )

    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    try:
        profile = fetch_json(GITHUB_URL, args.timeout)
        posts = fetch_json(POSTS_URL, args.timeout)
        validate_responses(profile, posts)

        args.output_dir.mkdir(parents=True, exist_ok=True)
        write_json(output_files[0], profile, args.force)
        write_json(output_files[1], posts, args.force)
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as error:
        print(f"Fetch failed: {error}", file=sys.stderr)
        return 1

    print(f"Saved GitHub profile: {output_files[0]}")
    print(f"Saved JSONPlaceholder posts: {output_files[1]} ({len(posts)} posts)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
