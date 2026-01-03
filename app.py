import streamlit as st
from streamlit_agraph import agraph, Node, Edge, Config
import networkx as nx
from data import get_violin_data, build_graph

st.set_page_config(layout="wide", page_title="Violin Learning Path")

# --- Data Loading ---
skills = get_violin_data()
G_nx = build_graph(skills)

# --- Sidebar Controls ---
st.sidebar.title("Controls")

# Search Box
search_query = st.sidebar.selectbox(
    "Search for a Skill",
    options=[""] + [s['label'] for s in skills],
    index=0
)

# Filter by Level
min_level = min(s['level'] for s in skills)
max_level = max(s['level'] for s in skills)
selected_level = st.sidebar.slider("Max Difficulty Level", min_level, max_level, max_level)

# Filter nodes based on level
filtered_nodes = [n for n, attr in G_nx.nodes(data=True) if attr['level'] <= selected_level]

# If a search query is active, ensure the searched node is included even if level is filtered out
searched_node_id = None
if search_query:
    for s in skills:
        if s['label'] == search_query:
            searched_node_id = s['id']
            if searched_node_id not in filtered_nodes:
                filtered_nodes.append(searched_node_id)
            break

G_sub = G_nx.subgraph(filtered_nodes)

# --- Graph Visualization Configuration ---
nodes = []
edges = []

# Helper to determine node color based on level
def get_color(level):
    # Blue (Easy) to Red (Hard) - Continuous-like scale
    colors = {
        1: "#313695", # Deep Blue
        2: "#4575b4",
        3: "#74add1",
        4: "#abd9e9",
        5: "#e0f3f8", # Light Blue/White
        6: "#fee090", # Light Yellow
        7: "#fdae61",
        8: "#f46d43",
        9: "#d73027",
        10: "#a50026" # Deep Red
    }
    return colors.get(level, "#cccccc")

# --- Layout Calculation ---
# We use networkx multipartite layout to arrange nodes by level (Left to Right)
# Add "Year" nodes to the graph for layout purposes
G_layout = G_sub.copy()
for i in range(min_level, max_level + 1):
    G_layout.add_node(f"year_{i}", level=i, label=f"Year {i}", is_axis=True)

# Compute layout
pos = nx.multipartite_layout(G_layout, subset_key="level", align="vertical")

# Scale and adjust positions
scale_x = 200
scale_y = 100
min_y_val = min(y for x, y in pos.values())
max_y_val = max(y for x, y in pos.values())

# Create Nodes
for node_id in G_layout.nodes():
    x, y = pos[node_id]
    
    # Check if it's an axis node
    is_axis = G_layout.nodes[node_id].get("is_axis", False)
    
    if is_axis:
        # Position axis nodes at the bottom
        # In vis.js, positive y is down? No, usually standard Cartesian or inverted.
        # Let's assume we want them at a fixed "bottom" coordinate.
        # We'll set a large Y value to place them at the bottom.
        final_x = x * scale_x * 5 # Spread out horizontally
        final_y = 600 # Fixed bottom position
        
        nodes.append(Node(
            id=node_id,
            label=G_layout.nodes[node_id]['label'],
            size=20,
            shape="text", # Text only
            x=final_x,
            y=final_y,
            fixed={'x': True, 'y': True}, # Fix position
            font={'size': 20, 'face': 'arial', 'color': '#555555'}
        ))
    else:
        # Normal skill nodes
        node_data = G_sub.nodes[node_id]
        final_x = x * scale_x * 5
        final_y = y * scale_y * -5 # Invert Y to match typical top-down or bottom-up preference? 
                                   # multipartite gives -1 to 1. 
                                   # Let's spread them out.
        
        nodes.append(Node(
            id=node_id,
            label=node_data['label'],
            size=25,
            shape="dot",
            color=get_color(node_data['level']),
            title=node_data['description'], # Tooltip
            x=final_x,
            y=final_y,
            font={'color': 'black'}
        ))

# --- Edge Styling ---
# We need to know the selected node to highlight edges
# Since agraph returns the selection from the *previous* run, we can use st.session_state or just the return value logic.
# However, agraph is called later. 
# To make this work dynamically, we might need to rely on the fact that Streamlit reruns the script.
# We can check query params or session state if agraph stores it, but agraph just returns the value.
# We will use a placeholder or default, and if the user clicks, the script reruns and we update the edges.
# But wait, 'clicked_node_id' is defined AFTER this block in the original code.
# We need to move the agraph call UP or use a two-pass approach? No, Streamlit is linear.
# The 'clicked_node_id' variable comes from the *return value* of agraph.
# On the first run, it's None. On subsequent runs (after click), it has a value.
# So we can use a session state variable to store the "last clicked" to style edges?
# Actually, agraph returns the value from the frontend interaction immediately on rerun.
# So we can't style edges based on the *current* click before calling agraph.
# BUT, we can style them based on the *previous* click (which triggered the rerun).
# So yes, we can use `st.session_state` to store the selection and use it here.

# Initialize session state for selection if not present
if 'selected_node' not in st.session_state:
    st.session_state['selected_node'] = None

# Check if we have a search query, which overrides click
target_highlight_id = searched_node_id if searched_node_id else st.session_state['selected_node']

for source, target in G_sub.edges():
    # Default style
    width = 1
    color = "#cccccc"
    
    # Highlight if connected to selected node
    if target_highlight_id and (source == target_highlight_id or target == target_highlight_id):
        width = 4
        color = "#555555" # Darker grey for highlight
    
    edges.append(Edge(
        source=source,
        target=target,
        color=color,
        width=width,
        type="CURVE_SMOOTH"
    ))

config = Config(
    width="100%",
    height=700,
    directed=True,
    physics=False, # Disable physics to keep our calculated layout
    collapsible=False,
    interaction={'hover': True}
)
# --- Layout ---
col_graph, col_details = st.columns([3, 1])

with col_graph:
    st.title("Violin Skill Tree")
    
    # Color Scale Legend
    st.markdown("""
    <div style="display: flex; align-items: center; margin-bottom: 10px; padding: 10px; background-color: #f0f2f6; border-radius: 5px;">
        <span style="margin-right: 10px; font-weight: bold;">Difficulty:</span>
        <span style="margin-right: 5px;">Easy (Level 1)</span>
        <div style="flex-grow: 1; height: 15px; background: linear-gradient(to right, #313695, #4575b4, #74add1, #abd9e9, #e0f3f8, #fee090, #fdae61, #f46d43, #d73027, #a50026); border-radius: 7px; margin: 0 10px;"></div>
        <span style="margin-left: 5px;">Hard (Level 10)</span>
    </div>
    """, unsafe_allow_html=True)

    # agraph returns the id of the clicked node
    clicked_node_id = agraph(nodes=nodes, edges=edges, config=config)
    
    # Update session state
    if clicked_node_id:
        st.session_state['selected_node'] = clicked_node_id

    # Determine which node to show details for
    # Priority: Search Selection > Clicked Node
    selected_node_id = searched_node_id if searched_node_id else clicked_node_id

with col_details:
    st.subheader("Skill Details")
    
    if selected_node_id:
        # Find the selected node data
        # Note: selected_node_id might be None if nothing is clicked
        try:
            node_data = G_nx.nodes[selected_node_id]
            
            st.markdown(f"#### {node_data['label']}")
            st.caption(f"Level: {node_data['level']}")
            
            st.write(node_data['description'])
            
            with st.expander("Prerequisites", expanded=True):
                prereqs = list(G_nx.predecessors(selected_node_id))
                if prereqs:
                    for p in prereqs:
                        p_data = G_nx.nodes[p]
                        st.write(f"- {p_data['label']}")
                else:
                    st.write("None")

            with st.expander("Recommended Pieces"):
                if node_data['pieces']:
                    for piece in node_data['pieces']:
                        st.write(f"- {piece}")
                else:
                    st.write("No specific pieces listed.")

            with st.expander("Exercises"):
                if node_data['exercises']:
                    for ex in node_data['exercises']:
                        st.write(f"- {ex}")
                else:
                    st.write("No specific exercises listed.")
                
        except KeyError:
            st.info("Select a node to see details.")
    else:
        st.info("Click on a node in the graph to view details.")
