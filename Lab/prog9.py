import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
X = np.linspace(-3,3,100)
Y = np.sin(X) + np.random.normal(0,0.1,100)

x_matrix = np.c_[np.ones(X.shape[0]), X]

def get_weights(query_point, x, tau):
    return np.exp(-((x - query_point) ** 2) / (2 * tau ** 2))

def locally_weighted_regression(query_x, X, Y, tau):
    w = np.diag(get_weights(query_x, X, tau))
    theta = np.linalg.pinv(x_matrix.T @ w @ x_matrix) @ x_matrix.T @ w @ Y
    return np.array([1, query_x]) @ theta

tau_values = [0.1, 0.3, 1.0]
plt.figure(figsize= (10, 6))

for tau in tau_values:
    Y_pred = np.array([locally_weighted_regression(x, X, Y, tau) for x in X])
    plt.plot(X, Y_pred, label=f'Tau = {tau}')


plt.scatter(X, Y, color='black', label="Original Data", alpha=0.5)
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Locally weighgted Regression with Different tau Values")
plt.legend()
plt.show()