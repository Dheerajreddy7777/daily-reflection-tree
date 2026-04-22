#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
Loads reflection-tree.json and walks the tree deterministically.
No LLM calls at runtime. Pure state machine.
"""

import json
import os
import sys
import time
from pathlib import Path


# ─── Colors ────────────────────────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    ITALIC  = "\033[3m"
    GOLD    = "\033[38;5;179m"
    SOFT    = "\033[38;5;245m"
    BLUE    = "\033[38;5;110m"
    GREEN   = "\033[38;5;108m"
    PURPLE  = "\033[38;5;139m"
    WHITE   = "\033[38;5;253m"
    ACCENT  = "\033[38;5;222m"


def clr(text, *codes):
    return "".join(codes) + str(text) + C.RESET


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def slow_print(text, delay=0.018):
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()


def divider(char="─", width=56, color=C.SOFT):
    print(clr(char * width, color))


def header():
    clear()
    print()
    print(clr("  Daily Reflection Tree", C.BOLD, C.GOLD))
    print(clr("  DeepThought · DT Fellowship", C.DIM, C.SOFT))
    print()
    divider()
    print()


# ─── Engine ────────────────────────────────────────────────────────────────
class ReflectionEngine:
    def __init__(self, tree_path: str):
        with open(tree_path, 'r') as f:
            data = json.load(f)
        self.nodes = {n['id']: n for n in data['nodes']}
        self.interpolations = None
        for n in data['nodes']:
            if n['type'] == 'summary' and 'interpolations' in n:
                self.interpolations = n['interpolations']
        self.reset()

    def reset(self):
        self.state = {
            'locus':       {'internal': 0, 'external': 0, 'self_harsh': 0},
            'orientation': {'contribution': 0, 'entitlement': 0, 'neutral': 0},
            'radius':      {'self': 0, 'team': 0, 'other': 0, 'wide': 0},
            'answers':     {},
            'path':        [],
            'dominants':   {}
        }
        self.current_id = 'START'

    def current(self):
        return self.nodes[self.current_id]

    def apply_signal(self, signal):
        if not signal:
            return
        parts = signal.split(':')
        if len(parts) != 2:
            return
        axis, key = parts
        if key.startswith('dominant_'):
            self.state['dominants'][axis] = key
        elif axis in self.state and key in self.state[axis]:
            self.state[axis][key] += 1

    def route_decision(self, node):
        routing = node.get('routing')

        if routing == 'locus_dominant':
            l = self.state['locus']
            if l['self_harsh'] >= 1:
                return 'A1_R_HARSH'
            if l['internal'] > l['external']:
                return 'A1_R_INTERNAL'
            return 'A1_R_EXTERNAL'

        if routing == 'orientation_dominant':
            o = self.state['orientation']
            if o['contribution'] > o['entitlement']:
                return 'A2_R_CONTRIBUTION'
            if o['entitlement'] > o['contribution']:
                return 'A2_R_ENTITLEMENT'
            return 'A2_R_NEUTRAL'

        if routing == 'radius_dominant':
            r = self.state['radius']
            if r['self'] > (r['team'] + r['other'] + r['wide']):
                return 'A3_R_NARROW'
            if r['wide'] >= 1 or r['other'] >= 2:
                return 'A3_R_WIDE'
            return 'A3_R_TEAM'

        if isinstance(routing, list):
            for rule in routing:
                answer_node = rule['condition']
                answer = self.state['answers'].get(answer_node)
                if answer and answer in rule['values']:
                    return rule['next']

        return None

    def advance(self, selected_value=None):
        node = self.nodes[self.current_id]
        self.state['path'].append(self.current_id)
        self.state['answers'][self.current_id] = selected_value

        # Apply option signal
        if node.get('options') and selected_value:
            for opt in node['options']:
                if opt['value'] == selected_value and opt.get('signal'):
                    self.apply_signal(opt['signal'])

        # Apply node signal
        if node.get('signal'):
            self.apply_signal(node['signal'])

        # Determine next
        next_id = None
        if node.get('target'):
            next_id = node['target']
        elif node.get('options') and selected_value:
            for opt in node['options']:
                if opt['value'] == selected_value:
                    next_id = opt.get('next')
                    break
        if node['type'] == 'decision':
            next_id = self.route_decision(node)

        if next_id:
            self.current_id = next_id
            # Auto-skip decision nodes
            if self.nodes[next_id]['type'] == 'decision':
                return self.advance(None)

        return self.current()

    def get_summary_text(self):
        if not self.interpolations:
            return ""
        ld = self.state['dominants'].get('locus', 'dominant_external')
        od = self.state['dominants'].get('orientation', 'dominant_neutral')
        rd = self.state['dominants'].get('radius', 'dominant_self')

        l_text = self.interpolations['locus_summary'].get(ld, '')
        o_text = self.interpolations['orientation_summary'].get(od, '')
        r_text = self.interpolations['radius_summary'].get(rd, '')

        return (
            f"Today you {l_text}.\n\n"
            f"When it came to the people around you, you {o_text}.\n\n"
            f"And the world you were operating in today felt {r_text}."
        )


# ─── Renderer ──────────────────────────────────────────────────────────────
class CLIRenderer:
    def __init__(self, engine: ReflectionEngine):
        self.engine = engine

    def render(self, node):
        t = node['type']
        if t == 'start':       self.render_start(node)
        elif t == 'question':  self.render_question(node)
        elif t == 'reflection':self.render_reflection(node)
        elif t == 'bridge':    self.render_bridge(node)
        elif t == 'summary':   self.render_summary(node)
        elif t == 'end':       self.render_end(node)

    def render_start(self, node):
        header()
        print(clr("  Evening check-in", C.DIM, C.SOFT))
        print()
        for line in node['text'].split('\n'):
            slow_print(clr(f"  {line}", C.WHITE, C.BOLD), delay=0.012)
        print()
        divider()
        input(clr("\n  Press Enter to begin...", C.DIM, C.SOFT))
        self.engine.advance(None)
        self.render(self.engine.current())

    def render_question(self, node):
        header()
        axis = self._axis_label(node['id'])
        if axis:
            print(clr(f"  {axis}", C.DIM, C.SOFT))
            print()

        # Question text
        for line in node['text'].split('\n'):
            slow_print(clr(f"  {line}", C.BOLD, C.WHITE), delay=0.01)
        print()
        divider()
        print()

        letters = ['A', 'B', 'C', 'D', 'E']
        options = node['options']
        for i, opt in enumerate(options):
            letter = clr(f"  {letters[i]})", C.GOLD, C.BOLD)
            label = clr(f" {opt['label']}", C.SOFT)
            print(f"{letter}{label}")
        print()

        # Get input
        while True:
            try:
                choice = input(clr("  Your answer: ", C.DIM, C.SOFT)).strip().upper()
                valid = [letters[i] for i in range(len(options))]
                if choice in valid:
                    idx = valid.index(choice)
                    print()
                    print(clr(f"  ✓ {options[idx]['label']}", C.GREEN))
                    time.sleep(0.8)
                    next_node = self.engine.advance(choice)
                    self.render(next_node)
                    break
                else:
                    print(clr(f"  Please enter one of: {', '.join(valid)}", C.SOFT))
            except KeyboardInterrupt:
                print(clr("\n\n  Session ended. See you tomorrow.", C.SOFT))
                sys.exit(0)

    def render_reflection(self, node):
        header()
        print(clr("  ◈  Insight", C.PURPLE, C.BOLD))
        print()
        divider(char="─", color=C.PURPLE)
        print()
        for line in node['text'].split('\n'):
            if line:
                slow_print(clr(f"  {line}", C.ITALIC, C.SOFT), delay=0.015)
            else:
                print()
        print()
        divider(char="─", color=C.PURPLE)
        print()
        input(clr("  Press Enter to continue...", C.DIM, C.SOFT))
        next_node = self.engine.advance(None)
        self.render(next_node)

    def render_bridge(self, node):
        header()
        print(clr("  ·  ·  ·", C.DIM, C.SOFT))
        print()
        slow_print(clr(f"  {node['text']}", C.SOFT, C.ITALIC), delay=0.02)
        print()
        input(clr("  Press Enter to continue...", C.DIM, C.SOFT))
        next_node = self.engine.advance(None)
        self.render(next_node)

    def render_summary(self, node):
        header()
        print(clr("  ◈  Your Reflection", C.GOLD, C.BOLD))
        print()
        divider(color=C.GOLD)
        print()

        # Axis summary
        l = self.engine.state['locus']
        o = self.engine.state['orientation']
        r = self.engine.state['radius']

        l_dom = "Victor" if l['internal'] > l['external'] else "Navigating"
        o_dom = "Contributing" if o['contribution'] > o['entitlement'] else ("Reflecting on Recognition" if o['entitlement'] > o['contribution'] else "Heads-down")
        r_dom = "Wide Radius" if (r['wide'] >= 1 or r['other'] >= 2) else ("Team-aware" if r['team'] >= 2 else "Self-focused")

        print(clr(f"  Locus       ", C.DIM, C.SOFT) + clr(l_dom, C.BLUE, C.BOLD))
        print(clr(f"  Orientation ", C.DIM, C.SOFT) + clr(o_dom, C.GREEN, C.BOLD))
        print(clr(f"  Radius      ", C.DIM, C.SOFT) + clr(r_dom, C.PURPLE, C.BOLD))
        print()
        divider(color=C.GOLD)
        print()

        # Interpolated summary
        summary = self.engine.get_summary_text()
        for line in summary.split('\n'):
            if line:
                slow_print(clr(f"  {line}", C.SOFT), delay=0.012)
            else:
                print()
        print()

        # Node closing text
        for line in node['text'].split('\n'):
            if line:
                slow_print(clr(f"  {line}", C.WHITE), delay=0.012)
            else:
                print()
        print()
        divider(color=C.GOLD)
        input(clr("\n  Press Enter to finish...", C.DIM, C.SOFT))
        next_node = self.engine.advance(None)
        self.render(next_node)

    def render_end(self, node):
        header()
        print()
        slow_print(clr(f"  {node['text']}", C.GOLD, C.ITALIC, C.BOLD), delay=0.05)
        print()
        print()
        print(clr("  ─────────────────────────────────────────", C.DIM))
        print(clr("  Daily Reflection Tree · DT Fellowship", C.DIM, C.SOFT))
        print()

    def _axis_label(self, node_id):
        if node_id.startswith('A1'):
            return "Axis 1 · Locus — Victim ↔ Victor"
        elif node_id.startswith('A2'):
            return "Axis 2 · Orientation — Entitlement ↔ Contribution"
        elif node_id.startswith('A3'):
            return "Axis 3 · Radius — Self ↔ Altrocentric"
        return None


# ─── Main ───────────────────────────────────────────────────────────────────
def main():
    # Find tree file
    script_dir = Path(__file__).parent
    tree_path = script_dir.parent / 'tree' / 'reflection-tree.json'

    if not tree_path.exists():
        # Try same directory
        tree_path = script_dir / 'reflection-tree.json'

    if not tree_path.exists():
        print(f"Error: Could not find reflection-tree.json")
        print(f"Expected at: {tree_path}")
        sys.exit(1)

    engine = ReflectionEngine(str(tree_path))
    renderer = CLIRenderer(engine)

    try:
        renderer.render(engine.current())
    except KeyboardInterrupt:
        print(clr("\n\n  Session ended early. See you tomorrow.", C.SOFT))
        sys.exit(0)


if __name__ == '__main__':
    main()
