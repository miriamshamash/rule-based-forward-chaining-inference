import json

class ForwardChainer:
    def __init__(self, json_file_path=None):
        """
        Initialize ForwardChecker.
        
        Args:
            json_file_path (str): Path to the JSON file containing a specified knowledge base.
        """

        if json_file_path:
            with open(json_file_path, 'r') as file:
                data = json.load(file)

            self.clauses = data['clauses']

    def fc_entails(self, query):
        """
        Initialize ForwardChecker.
        
        Args:
            query (str): A specific symbol that we wish to check is entailed by the knowledge base (KB)

        Returns:
            bool : True if the symbol "query" is entailed by the KB, false if it is not.
        
        """
        entailed = False
        clauses = []  # Clauses[c]: a list of all rules/facts in the KB
        count = []    # Count[i]: tracks how many premise symbols in clause i have not yet been inferred as true
        inferred = {} # Inferred[s]: keeps track of whether each symbol s has already been processed
        agenda = []   # Agenda[a]: list of symbols currently known to be true

        for clause_list in self.clauses:
            # Split into premise and conclusion
            if len(clause_list) == 1:
                premise_symbols = []                    # Found a known fact
                conclusion_symbol = clause_list[0]
            else:
                premise_symbols = clause_list[:-1]       # Premise = n-1 elements
                conclusion_symbol = clause_list[-1]      # Conclusion = last element, head of implication

            clause_entry = {"premise": premise_symbols, "conclusion": conclusion_symbol}
            clauses.append(clause_entry)

            # Build out count
            count.append(len(premise_symbols))

            # Build out inferred
            for symbol in premise_symbols:
                inferred[symbol] = False
            inferred[conclusion_symbol] = False

            # Build out agenda
            if len(premise_symbols) == 0:
                agenda.append(conclusion_symbol)

        # Forward Chaining
        while len(agenda) > 0:
            p = agenda.pop(0)

            if p == query:
                entailed = True
                break

            if inferred[p] == False:
                inferred[p] = True

                for i in range(len(clauses)):
                    premise = clauses[i]["premise"]
                    conclusion = clauses[i]["conclusion"]

                    if p in premise:
                        count[i] -= 1
                        if count[i] == 0:
                            agenda.append(conclusion)

        return entailed
        

def main():
    fc = ForwardChainer("./knowledge_bases/kb_6.json")
    print("Knowledge Base is: ")
    print(fc.clauses)

    while True:
        check_entail = input("Query symbol to check (or type STOP to end): ")
        if check_entail == "STOP":
            break

        ent = fc.fc_entails(check_entail)
        print(check_entail, "entailed?", ent)
        print()

if __name__ == "__main__":
    main()
