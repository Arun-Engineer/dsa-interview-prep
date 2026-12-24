# Goal: turn a list of search hits into one string, the LLM'S only source of truth
# IN: hits, a list of DICTS, each with text, source, section
# OUT: one STR. Each hit formatted as "[label]\ntext\n\n", all joined together, in order.
# Reuse: make_label(hit) (already built, don't rewrite it).

def build_context(hits):

    label = make_label(hits)

    return "[label]\n + hits['text']\n\n"