import matplotlib.pyplot as plt

def plot(values, title, filename):
    plt.figure()
    plt.plot(values)
    plt.title(title)
    plt.savefig(filename)
    plt.close()