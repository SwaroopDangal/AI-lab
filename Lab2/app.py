import streamlit as st

import main

BOARD_SIZE = 3
DEFAULT_START = (
    (0, 1, 3),
    (4, 2, 6),
    (7, 5, 8),
)

HEURISTICS = {
    "Misplaced tiles": main.misplaced_tiles,
    "Manhattan distance": main.manhattan_distance,
    "Misplaced + Manhattan": lambda s: main.misplaced_tiles(s) + main.manhattan_distance(s),
}


def flatten(board):
    return [value for row in board for value in row]


def unflatten(values):
    return tuple(
        tuple(values[i * BOARD_SIZE:(i + 1) * BOARD_SIZE])
        for i in range(BOARD_SIZE)
    )


def render_board(board):
    cell_style = (
        "width:72px;height:72px;display:flex;align-items:center;justify-content:center;"
        "border:1px solid #d0d7de;border-radius:12px;font-size:28px;font-weight:700;"
        "background:#f6f8fa;color:#0f172a;"
    )
    rows_html = ""
    for row in board:
        cells = "".join(
            f"<div style='{cell_style}'>{value if value else ''}</div>"
            for value in row
        )
        rows_html += f"<div style='display:flex;gap:10px;margin-bottom:10px;'>{cells}</div>"
    return (
        "<div style='display:inline-block;padding:12px;border-radius:16px;"
        f"background:white;box-shadow:0 8px 24px rgba(15,23,42,0.08);'>{rows_html}</div>"
    )


st.set_page_config(page_title="Six Puzzle Solver", page_icon="🧩", layout="wide")
st.title("Six Puzzle / Sliding Puzzle Solver")
st.caption("Enter a 3×3 board, choose a heuristic, and solve the puzzle with A*.")

st.subheader("Start state")
defaults = flatten(DEFAULT_START)
values = []
for row_index in range(BOARD_SIZE):
    columns = st.columns(BOARD_SIZE)
    for col_index in range(BOARD_SIZE):
        i = row_index * BOARD_SIZE + col_index
        with columns[col_index]:
            values.append(
                st.number_input(
                    f"Cell {i + 1}",
                    min_value=0,
                    max_value=8,
                    value=defaults[i],
                    step=1,
                    label_visibility="collapsed",
                )
            )

start_state = unflatten(values)

st.markdown(render_board(start_state), unsafe_allow_html=True)

heuristic_name = st.selectbox("Heuristic", list(HEURISTICS))
heuristic = HEURISTICS[heuristic_name]

if st.button("Solve puzzle", type="primary"):
    if set(flatten(start_state)) != set(range(BOARD_SIZE * BOARD_SIZE)):
        st.error("Please use every value from 0 to 8 exactly once.")
    else:
        path, expanded = main.astar(start_state, heuristic)
        if path is None:
            st.warning("No solution was found from this start state.")
        else:
            st.success(f"Solved in {len(path) - 1} moves after expanding {expanded} states.")
            step = st.slider("Solution step", 0, len(path) - 1, len(path) - 1)
            st.markdown(render_board(path[step]), unsafe_allow_html=True)
            st.write(f"Step {step} of {len(path) - 1}")

            with st.expander("Show full solution path"):
                for i, state in enumerate(path):
                    st.write(f"Step {i}")
                    st.markdown(render_board(state), unsafe_allow_html=True)