import click

from decision_tree import train_decision_tree
from kmeans import KMeansTrain
from perceptron import perceptron_train_xor
from regression import regression


@click.group()
def main():
    pass

@main.command()
def decision_tree():
    print('Arbol de Decision')
    train_decision_tree()

@main.command()
def kmeans():
    print('K Means')
    KMeansTrain()

@main.command()
def regressions():
    print('Linear Regression')
    regression()

@main.command()
#@click.option('--measure', '-m', is_flag=True, default=True)
def perceptron():
    print('Perceptron XOR')
    perceptron_train_xor()


if __name__ == "__main__":
    main()