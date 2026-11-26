#!/usr/bin/env python3
"""Plays the compiled game in a headless browser.

1. Opens every story passage and checks that it renders without a SugarCube
   error and that every image in it loads.
2. Plays the game from the opening scene to every ending, clicking the
   links in the browser the way a player would.

Needs Playwright:  pip install playwright && python -m playwright install chromium
"""
from __future__ import annotations

import functools
import http.server
import json
import os
import re
from collections import deque
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SPECIAL = {"StoryInit", "StoryInterface", "GameTitle", "storyAuthor", "storyLogo"}


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class QuietServer(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        pass  # the browser cancels media downloads when a test moves on


def routes_to_endings() -> dict[str, list[str]]:
    """Shortest route through the story's links from the opening scene to each ending."""
    graph: dict[str, list[str]] = {}
    for block in re.split(r"^::\s*", (ROOT / "Home.twee").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        name = re.split(r"\s+(?=\[|\{)", head, maxsplit=1)[0].strip()
        targets = []
        for link in re.findall(r"\[\[([^\]]+)\]\]", body):
            if "->" in link:
                link = link.rsplit("->", 1)[1]
            elif "<-" in link:
                link = link.split("<-", 1)[0]
            elif "|" in link:
                link = link.rsplit("|", 1)[1]
            targets.append(link.strip())
        graph[name] = targets
    # The game's one locked door: the secret compartment needs the key from KeyDiscovery,
    # and the opening scene only offers KeyDiscovery while the backpack is empty.
    def allowed(here: str, nxt: str, has_key: bool) -> bool:
        if nxt == "SecretCompartment":
            return has_key
        if here == "Awakening" and nxt == "KeyDiscovery":
            return not has_key
        return True

    start = ("Awakening", False)
    previous = {start: None}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        node, has_key = state
        for nxt in graph.get(node, []):
            if not allowed(node, nxt, has_key):
                continue
            new = (nxt, has_key or nxt == "KeyDiscovery")
            if new not in previous:
                previous[new] = state
                queue.append(new)
    routes = {}
    for ending in (n for n in graph if n.endswith("Ending")):
        candidates = []
        for state in (st for st in previous if st[0] == ending):
            route = []
            while state:
                route.append(state[0])
                state = previous[state]
            candidates.append(route[::-1])
        routes[ending] = min(candidates, key=len)
    return routes


def serve() -> tuple[QuietServer, str]:
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    server = QuietServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/"


def passage_problems(page) -> list[str]:
    return page.evaluate("""() => {
        const out = [];
        const root = document.querySelector('#passages');
        root.querySelectorAll('.error-view, .error').forEach(e => out.push('error: ' + e.textContent.trim().slice(0, 120)));
        root.querySelectorAll('img').forEach(i => { if (i.complete && i.naturalWidth === 0) out.push('image did not load: ' + i.getAttribute('src')); });
        if (!root.textContent.trim()) out.push('passage is empty');
        const raw = root.innerText.split('\\n').find(line => /<<|>>|\\[\\[/.test(line));
        if (raw) out.push('unrendered markup: ' + raw.trim().slice(0, 80));
        return out;
    }""")


def main() -> None:
    server, url = serve()
    failures: list[str] = []
    endings: set[str] = set()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_function("() => window.SugarCube && SugarCube.Story")
        page.wait_for_timeout(500)

        names = page.evaluate("() => { const r = SugarCube.Story.getAllRegular(); return (r instanceof Map) ? [...r.keys()] : Object.keys(r); }")
        story = sorted(n for n in names if n not in SPECIAL)
        for name in story:
            page.evaluate(f"() => SugarCube.Engine.play({json.dumps(name)})")
            page.wait_for_timeout(60)
            failures += [f"{name}: {p}" for p in passage_problems(page)]
        print(f"PASS: {len(story)} passages render, with every image loading" if not failures else "")

        page.close()
        for ending, route in sorted(routes_to_endings().items()):
            context = browser.new_context()  # a fresh game, with an empty backpack
            page = context.new_page()
            page.goto(url)
            page.wait_for_function("() => window.SugarCube && SugarCube.State.passage === 'Awakening'")
            for here, nxt in zip(route, route[1:]):
                page.wait_for_timeout(40)
                link = page.query_selector(f"#passages a.link-internal[data-passage={json.dumps(nxt)}]")
                if link is None:
                    failures.append(f"no link from {here} to {nxt}")
                    break
                link.click()
                failures += [f"{nxt}: {p}" for p in passage_problems(page)]
            if page.evaluate("() => SugarCube.State.passage") == ending:
                endings.add(ending)
                print(f"PASS: reached {ending} in {len(route) - 1} choices")
            context.close()
        browser.close()
    server.shutdown()

    if failures:
        raise SystemExit("FAIL:\n  " + "\n  ".join(dict.fromkeys(failures)))
    print(f"PASS: all {len(endings)} endings reached by clicking through from the opening scene")


if __name__ == "__main__":
    main()
