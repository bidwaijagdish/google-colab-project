def example_function(data):
    """
    Example utility function that processes input data.
    
    Parameters:
    data (list): A list of numerical values to be processed.
    
    Returns:
    list: A list of processed values.
    """
    return [x * 2 for x in data]

def visualize_data(data):
    """
    Example utility function that visualizes input data using matplotlib.
    
    Parameters:
    data (list): A list of numerical values to be visualized.
    """
    import matplotlib.pyplot as plt
    
    plt.plot(data)
    plt.title('Data Visualization')
    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.show()