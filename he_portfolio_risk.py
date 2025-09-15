import tenseal as ts
import numpy as np
import matplotlib.pyplot as plt

# 假設三個部門，每個部門有三支股票的權重與收益
department_weights = [[0.3,0.4,0.3], [0.2,0.5,0.3], [0.25,0.25,0.5]]
department_returns = [[0.01,0.02,0.015], [0.005,0.025,0.01], [0.012,0.018,0.02]]

scale_factor = 1000  # 放大數值以減少 CKKS 誤差
num_stocks = len(department_returns[0])

# 建立 CKKS Context
he_context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60,40,40,60]
)
he_context.global_scale = 2**30
he_context.generate_galois_keys()

# 各部門加密加權收益
encrypted_department_weighted_returns = []
for weights, returns in zip(department_weights, department_returns):
    enc_weights = ts.ckks_vector(he_context, weights)
    enc_weighted_returns = enc_weights * (np.array(returns) * scale_factor)
    encrypted_department_weighted_returns.append(enc_weighted_returns)

# 中央合併所有部門加密加權收益
encrypted_portfolio_weighted_total = encrypted_department_weighted_returns[0]
for enc_dept in encrypted_department_weighted_returns[1:]:
    encrypted_portfolio_weighted_total += enc_dept

# 計算整體加密平均收益
encrypted_portfolio_avg_return = encrypted_portfolio_weighted_total * (1/len(department_returns))

# 計算整體加密方差（先解密平方差再加密累加）
encrypted_portfolio_variance = ts.ckks_vector(he_context, np.zeros(num_stocks))
for enc_dept in encrypted_department_weighted_returns:
    diff_plain = np.array(enc_dept.decrypt()) - np.array(encrypted_portfolio_avg_return.decrypt())
    diff_squared = diff_plain * diff_plain
    encrypted_portfolio_variance += ts.ckks_vector(he_context, diff_squared)

encrypted_portfolio_variance = encrypted_portfolio_variance * (1/len(department_returns))

# 解密後縮小
portfolio_weighted_total = np.array(encrypted_portfolio_weighted_total.decrypt()) / scale_factor
portfolio_avg_return = np.array(encrypted_portfolio_avg_return.decrypt()) / scale_factor
portfolio_variance = np.maximum(np.array(encrypted_portfolio_variance.decrypt()) / (scale_factor**2), 0)  # 保正

print("整體加密合併加權收益:", portfolio_weighted_total)
print("整體加密平均收益:", portfolio_avg_return)
print("整體加密收益方差:", portfolio_variance)

# 可視化結果
stocks = ['Stock1', 'Stock2', 'Stock3']
x = np.arange(len(stocks))
width = 0.25

fig, ax = plt.subplots()
ax.bar(x - width/2, portfolio_avg_return, width, label='Avg Return')
ax.bar(x + width/2, portfolio_variance, width, label='Variance')
ax.set_ylabel('Value')
ax.set_title('Encrypted Portfolio Avg Return & Variance')
ax.set_xticks(x)
ax.set_xticklabels(stocks)
ax.legend()
plt.show()

