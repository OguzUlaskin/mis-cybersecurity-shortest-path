# Cybersecurity Attack-Path Optimization in a University Information System

## 1. Real-World Problem Context

Universities rely on many connected information systems such as public websites, web servers, API servers, authentication services, employee devices, internal networks, admin portals, and student databases.

In this project, a hypothetical but realistic university information system is modeled as a cybersecurity attack-path network. The main concern is that an attacker may start from the external internet and try to reach the Student Database, which contains sensitive student-related information.

The goal of this project is to identify the lowest-effort attack route from the External Internet to the Student Database. This result can help university IT managers understand which systems and connections should be prioritized for cybersecurity improvements.

This project is related to Management Information Systems because it focuses on information systems infrastructure, cybersecurity risk analysis, and data-driven managerial decision making.

## 2. Problem Definition

The university information systems department wants to answer the following question:

Which path represents the lowest-effort cybersecurity attack route from the External Internet to the Student Database?

Each system component is represented as a node. Each possible attacker movement between two components is represented as a directed edge. Each edge has an attack_effort score.

A lower attack effort score means that the movement is easier for an attacker and therefore more risky. A higher attack effort score means that the movement is more difficult.

The objective is to minimize the total attack effort from the source node to the target node.

- Source node: External Internet
- Target node: Student Database
- Optimization model: Shortest Path Problem
- Algorithm used: Dijkstra's shortest path algorithm through NetworkX

## 3. Network Model

The network is modeled as a directed weighted graph.

- Nodes represent components of the university information system.
- Edges represent possible attacker movement paths.
- Edge weights represent attack effort scores.
- The shortest path represents the lowest-effort attack route.

The graph is defined as:

G = (N, E)

Where:

- N is the set of nodes.
- E is the set of directed edges.
- w(i, j) is the attack effort score between node i and node j.

The objective is:

Minimize the sum of attack effort scores from External Internet to Student Database.

## 4. Nodes and Edges

The project includes 9 nodes and 12 directed edges. This satisfies the minimum project requirements of at least 6 nodes and at least 8 edges.

### Nodes

| Node | Description |
|---|---|
| External Internet | The external internet environment outside the university |
| Public Website | Public-facing university website |
| Web Server | Server hosting the web application |
| API Server | Server used for application data exchange |
| Authentication Server | System responsible for login and authentication |
| Employee Laptop | Employee endpoint device |
| Internal Network | University internal network |
| Admin Portal | Administrative management portal |
| Student Database | Critical database containing student information |

### Edges

| Source | Target | Attack Effort |
|---|---|---:|
| External Internet | Public Website | 2 |
| Public Website | Web Server | 3 |
| Web Server | API Server | 2 |
| API Server | Authentication Server | 4 |
| Authentication Server | Student Database | 6 |
| External Internet | Employee Laptop | 4 |
| Employee Laptop | Internal Network | 2 |
| Internal Network | Admin Portal | 3 |
| Admin Portal | Student Database | 2 |
| Web Server | Internal Network | 5 |
| API Server | Admin Portal | 4 |
| Public Website | API Server | 6 |

The dataset is stored in:

data/network_data.csv

## 5. Selected Algorithm

The selected optimization model is the Shortest Path Problem.

The shortest path problem is suitable for this project because the aim is to find the path with the minimum total attack effort from a starting point to a target point.

This project uses NetworkX's shortest path function with attack_effort as the edge weight. NetworkX applies an appropriate shortest path algorithm such as Dijkstra's algorithm for weighted graphs with nonnegative edge weights.

## 6. Python Implementation

The Python implementation is located in:

src/solution.py

The script performs the following steps:

1. Reads the dataset from data/network_data.csv.
2. Builds a directed weighted graph using NetworkX.
3. Calculates the lowest-effort attack path from External Internet to Student Database.
4. Prints the result in the terminal.
5. Saves the result to results/solution_output.txt.
6. Creates a network visualization and saves it as results/network_visualization.png.

The main Python libraries used are:

- NetworkX
- Matplotlib

## 7. Results

The shortest attack path found by the model is:

External Internet -> Employee Laptop -> Internal Network -> Admin Portal -> Student Database

The total attack effort score is:

11.0

This means that, based on the hypothetical dataset, the lowest-effort route to the Student Database is not through the public web server path. Instead, the weakest route passes through the employee laptop, internal network, and admin portal.

The Python script also creates the following output files:

- results/solution_output.txt
- results/network_visualization.png

## 8. Managerial Interpretation

The result shows that cybersecurity risk is not limited to public-facing systems such as the university website. In this model, the lowest-effort attack path passes through an employee laptop and the internal network.

This has important managerial implications. University IT managers should prioritize the following actions:

- Strengthen endpoint protection on employee laptops.
- Provide cybersecurity awareness training for employees.
- Use multi-factor authentication for admin systems.
- Segment the internal network to limit lateral movement.
- Monitor suspicious access attempts to the admin portal.
- Review access control policies for the Student Database.

The result supports data-driven cybersecurity decision making by showing which route should be treated as a priority risk path.

## 9. How to Run the Code

First, install the required Python packages:

py -m pip install -r requirements.txt

Then run the solution script:

py src\solution.py

If the python command is configured on the computer, the following commands may also be used:

python -m pip install -r requirements.txt

python src/solution.py

After running the code, the result files will be created inside the results folder.

Expected output files:

- results/solution_output.txt
- results/network_visualization.png

## 10. References

- NetworkX Documentation
- Matplotlib Documentation
- Python Documentation
- Course topic: Network Optimization Problems in Management Information Systems
