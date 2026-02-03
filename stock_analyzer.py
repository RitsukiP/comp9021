# Save this code in a file named 'stock_analyzer.py'

def parse_data(filename):
    """
    Reads the file and returns a dictionary {Symbol: [prices]}.
    """
    stock_dict = {}
    # TODO: Open file, iterate through lines
    # TODO: Parse 'SYMBOL: p1, p2...' format
    # TODO: Convert prices to integers and store in dict
    with open()
    return stock_dict

def filter_peaks(prices):
    """
    Returns a list of peak prices based on the rules.
    """
    peaks = []
    # TODO: Iterate through prices (hint: look at index i and i+1)
    # TODO: Apply logic: keep if prices[i] > prices[i+1]
    # TODO: Always append the last element
    return peaks

def visualize_trends(stock_dict):
    """
    Prints the formatted visualization for each stock.
    """
    # TODO: Iterate through the dictionary items
    # TODO: Get filtered peaks for each stock
    # TODO: Print the header (Symbol) and the bars
    pass

# --- Test Block ---
# Create a dummy file for testing
with open('stocks.txt', 'w') as f:
    f.write("AAPL: 150, 155, 153, 160, 158\n")
    f.write("\n") # Empty line to test robustness
    f.write("GOOG: 2800, 2805, 2790, 2810\n")
    f.write("TSLA: 900, 890, 895, 910, 905, 920")

# Run the functions
data = parse_data('stocks.txt')
print("Parsed Data:", data)
print("-" * 20)
visualize_trends(data)