from pathlib import Path
import csv
import networkx as nx
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# Project:
# Cybersecurity Attack-Path Optimization in a University
# Information System
#
# Model:
# Shortest Path Problem
#
# Purpose:
# This script identifies the lowest-effort cybersecurity attack
# path from the External Internet to the Student Database.
# ------------------------------------------------------------


def load_network_data(csv_path):
    """
    Reads the network data from a CSV file.

    Each row in the CSV file represents a directed connection
    between two information system components.

    Required CSV columns:
    - source
    - target
    - attack_effort
    """

    edges = []

    with open(csv_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {"source", "target", "attack_effort"}
        if not required_columns.issubset(reader.fieldnames):
            raise ValueError(
                "CSV file must contain source, target, and attack_effort columns."
            )

        for row in reader:
            source = row["source"].strip()
            target = row["target"].strip()
            attack_effort = float(row["attack_effort"])

            edges.append((source, target, attack_effort))

    return edges


def build_graph(edges):
    """
    Builds a directed graph using NetworkX.

    Nodes represent components of the university information system.
    Edges represent possible attacker movement paths.
    Edge weights represent attack effort scores.
    """

    graph = nx.DiGraph()

    for source, target, attack_effort in edges:
        graph.add_edge(source, target, attack_effort=attack_effort)

    return graph


def solve_shortest_path(graph, source_node, target_node):
    """
    Finds the path with the lowest total attack effort.

    The shortest path is calculated using the attack_effort
    value as the edge weight.
    """

    shortest_path = nx.shortest_path(
        graph,
        source=source_node,
        target=target_node,
        weight="attack_effort"
    )

    total_effort = nx.shortest_path_length(
        graph,
        source=source_node,
        target=target_node,
        weight="attack_effort"
    )

    return shortest_path, total_effort


def create_output_text(shortest_path, total_effort):
    """
    Creates a readable explanation of the optimization result.
    """

    path_text = " -> ".join(shortest_path)

    output = f"""
Cybersecurity Attack-Path Optimization Result
============================================

Selected optimization model:
Shortest Path Problem

Source node:
External Internet

Target node:
Student Database

Shortest attack path:
{path_text}

Total attack effort score:
{total_effort}

Managerial interpretation:
The result shows the lowest-effort route that an attacker could use to reach
the Student Database from the external environment. This path should be treated
as a priority risk route. University IT managers should strengthen the systems
located on this path by improving endpoint protection, access control,
multi-factor authentication, network segmentation, and monitoring.
"""

    return output.strip()


def save_visualization(graph, shortest_path, output_path):
    """
    Saves a network visualization as a PNG file.

    The red edges represent the selected shortest attack path.
    Other edges represent alternative possible attack paths.
    """

    plt.figure(figsize=(14, 8))

    # Fixed positions for a cleaner and more readable layout
    pos = {
        "External Internet": (10, 1.5),
        "Public Website": (8.5, 4.5),
        "Employee Laptop": (7.0, 0.0),
        "Web Server": (5.2, 3.2),
        "API Server": (5.6, 6.0),
        "Authentication Server": (8.2, 5.8),
        "Internal Network": (3.8, 2.2),
        "Admin Portal": (2.8, 4.8),
        "Student Database": (1.0, 6.4),
    }

    shortest_path_edges = list(zip(shortest_path, shortest_path[1:]))

    edge_colors = []
    edge_widths = []

    for edge in graph.edges():
        if edge in shortest_path_edges:
            edge_colors.append("red")
            edge_widths.append(3)
        else:
            edge_colors.append("gray")
            edge_widths.append(1.5)

    nx.draw_networkx_nodes(
        graph,
        pos,
        node_size=2200,
        node_color="lightblue"
    )

    nx.draw_networkx_edges(
        graph,
        pos,
        edge_color=edge_colors,
        width=edge_widths,
        arrows=True,
        arrowsize=20,
        arrowstyle='-|>'
    )

    nx.draw_networkx_labels(
        graph,
        pos,
        font_size=9,
        font_weight="bold"
    )

    edge_labels = nx.get_edge_attributes(graph, "attack_effort")

    nx.draw_networkx_edge_labels(
        graph,
        pos,
        edge_labels=edge_labels,
        font_size=8,
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.8)
    )

    plt.title(
        "Cybersecurity Attack-Path Network\nRed Path = Lowest Total Attack Effort",
        fontsize=14
    )

    plt.axis("off")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

def main():
    """
    Main function that runs the full optimization process.
    """

    # Project root is the main repository folder.
    # This makes the code work on any computer after downloading from GitHub.
    project_root = Path(__file__).resolve().parents[1]

    data_path = project_root / "data" / "network_data.csv"
    results_folder = project_root / "results"
    output_text_path = results_folder / "solution_output.txt"
    visualization_path = results_folder / "network_visualization.png"

    results_folder.mkdir(exist_ok=True)

    source_node = "External Internet"
    target_node = "Student Database"

    edges = load_network_data(data_path)
    graph = build_graph(edges)

    shortest_path, total_effort = solve_shortest_path(
        graph,
        source_node,
        target_node
    )

    output_text = create_output_text(shortest_path, total_effort)

    print(output_text)

    with open(output_text_path, mode="w", encoding="utf-8") as file:
        file.write(output_text)

    save_visualization(graph, shortest_path, visualization_path)

    print("\nFiles created successfully:")
    print(f"- {output_text_path}")
    print(f"- {visualization_path}")


if __name__ == "__main__":
    main()