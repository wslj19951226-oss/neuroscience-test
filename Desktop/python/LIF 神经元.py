from brian2 import *
import matplotlib.pyplot as plt

start_scope()

# 参数
tau = 10*ms

eqs = '''
dv/dt = (-(v + 65*mV) + I)/tau : volt
I : volt
'''

# 神经元
G = NeuronGroup(1, eqs,
                threshold='v > -50*mV',
                reset='v = -65*mV',
                method='exact')

G.v = -65*mV
G.I = 25*mV   # 🔥 调这个控制发放

# 记录
M = StateMonitor(G, 'v', record=True)

# 运行
run(100*ms)

# 画图
plt.plot(M.t/ms, M.v[0]/mV)
plt.xlabel('Time (ms)')
plt.ylabel('V (mV)')
plt.title('LIF neuron')
plt.show()