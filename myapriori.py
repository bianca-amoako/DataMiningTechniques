import sys
from collections import defaultdict

#read the dataset/grocery transactions
def load_transactions(filename):
    transactions = []
    with open(filename, 'r') as file:
        for line in file:
            items = line.strip().split() #strip white space and split items
            transactions.append(set(items)) #keep the transactions as unordered sets
    return transactions

#count the total occurences 
def get_support(itemset, transactions):
    count = sum(1 for transaction in transactions if itemset.issubset(transaction))
    return count

def generate_candidates(prev_frequent, k):
    candidates = set()
    itemsets = list(prev_frequent)
    for i in range(len(itemsets)):
        for j in range (i+1, len(itemsets)):
            union = itemsets[i] | itemsets[j]
            if len(union) == k:
                candidates.add(union)
    return candidates

def apriori(transactions, min_support_pct):
    min_support_count = int((min_support_pct / 100) * len(transactions))
    print(f"Min support count: {min_support_count}\n")

    #frequent 1-itemsets
    item_counts = defaultdict(int)
    for transaction in transactions:
        for item in transaction:
            item_counts[frozenset([item])] += 1 #immutable

    frequent_itemsets = dict()
    current_frequent = set()

    for itemset, count in item_counts.items():
        if count >= min_support_count:
            current_frequent.add(itemset)
            frequent_itemsets[itemset] = count

    k = 2
    while current_frequent:
        candidates = generate_candidates(current_frequent, k)
        candidate_counts = defaultdict(int)

        for transaction in transactions:
            for candidate in candidates:
                if candidate.issubset(transaction):
                    candidate_counts[candidate] += 1
        
        current_frequent = set()
        for itemset, count in candidate_counts.items():
            if count >= min_support_count:
                current_frequent.add(itemset)
                frequent_itemsets[itemset] = count

        k += 1
    return frequent_itemsets

def print_frequent_itemsets(frequent_itemsets):
    print("Frequent Itemsets:")
    for itemset, count in sorted(frequent_itemsets.items(), key = lambda x: (-len(x[0]), -x[1], sorted(x[0]))):
        items = ' '.join(sorted(itemset))
        print(f"{items}: {count}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python myapriori.py <filename> <min_support_percentage>")
        sys.exit(1)
    
    filename = sys.argv[1]
    min_support = float(sys.argv[2])

    transactions = load_transactions(filename)
    frequent_itemsets = apriori(transactions, min_support)
    print_frequent_itemsets(frequent_itemsets)

if __name__ == "__main__":
    main()