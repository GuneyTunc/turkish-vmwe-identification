"""Dependency-tree helpers over cupt Sentences."""

from __future__ import annotations

from collections import deque

from .cupt import Sentence


def adjacency(sent: Sentence) -> dict[int, list[int]]:
    """Undirected adjacency over token ids (root links excluded)."""
    adj: dict[int, list[int]] = {t.id: [] for t in sent.tokens}
    for t in sent.tokens:
        if t.head and t.head in adj:
            adj[t.id].append(t.head)
            adj[t.head].append(t.id)
    return adj


def distances_from(adj: dict[int, list[int]], start: int, max_dist: int) -> dict[int, int]:
    """BFS tree distances from `start`, limited to `max_dist` edges."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if dist[node] == max_dist:
            continue
        for nb in adj.get(node, ()):
            if nb not in dist:
                dist[nb] = dist[node] + 1
                queue.append(nb)
    return dist


def match_lemmas(sent: Sentence, adj: dict[int, list[int]], anchor_id: int,
                 other_lemmas: tuple[str, ...], lemma_of: dict[int, str],
                 max_dist: int) -> tuple[int, ...] | None:
    """Find tokens carrying `other_lemmas` within `max_dist` of the anchor (closest first)."""
    dist = distances_from(adj, anchor_id, max_dist)
    used = {anchor_id}
    chosen = [anchor_id]
    for lemma in other_lemmas:
        best = None
        for tid, d in dist.items():
            if tid in used or lemma_of[tid] != lemma:
                continue
            key = (d, abs(tid - anchor_id))
            if best is None or key < best[0]:
                best = (key, tid)
        if best is None:
            return None
        used.add(best[1])
        chosen.append(best[1])
    return tuple(sorted(chosen))
