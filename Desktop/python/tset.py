from brian2 import *
import matplotlib.pyplot as plt

start_scope()

# 参数
N_E = 80   # excitatory
N_I = 20   # inhibitory

tau = 10*ms
V_rest = -65*mV
V_reset = -65*mV
V_th = -50*mV

eqs = '''
dv/dt = (-(v - V_rest) + I)/tau : volt
I : volt
'''

# 神经元组
E = NeuronGroup(N_E, eqs, threshold='v>V_th', reset='v=V_reset', method='exact')
I = NeuronGroup(N_I, eqs, threshold='v>V_th', reset='v=V_reset', method='exact')

E.v = V_rest
I.v = V_rest

# 外部输入（驱动）
E.I = 20*mV
I.I = 18*mV

# 突触连接
S_EE = Synapses(E, E, on_pre='v_post += 1.5*mV')
S_EI = Synapses(E, I, on_pre='v_post += 1.5*mV')
S_IE = Synapses(I, E, on_pre='v_post -= 2.0*mV')

S_EE.connect(p=0.1)
S_EI.connect(p=0.1)
S_IE.connect(p=0.1)

# 记录 spike
M_E = SpikeMonitor(E)
M_I = SpikeMonitor(I)

# 运行
run(500*ms)

# 画图（raster plot）
plt.figure(figsize=(8,4))

plt.scatter(M_E.t/ms, M_E.i, s=5, label='E')
plt.scatter(M_I.t/ms, M_I.i + N_E, s=5, label='I')

plt.xlabel('Time (ms)')
plt.ylabel('Neuron index')
plt.legend()
plt.title('E/I network activity')

plt.show()
