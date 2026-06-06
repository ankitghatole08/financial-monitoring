import pandas as pd
import networkx as nx

transactions = pd.read_csv(
    "data/transactions.csv"
)

G = nx.from_pandas_edgelist(
    transactions,
    source="sender_id",
    target="receiver_id",
    edge_attr="amount",
    create_using=nx.DiGraph()
)

degree_centrality = nx.degree_centrality(G)

results = pd.DataFrame(
    {
        "customer_id": list(
            degree_centrality.keys()
        ),
        "centrality_score": list(
            degree_centrality.values()
        )
    }
)

results.to_csv(
    "data/network_scores.csv",
    index=False
)

print(
    results.sort_values(
        "centrality_score",
        ascending=False
    ).head(20)
)