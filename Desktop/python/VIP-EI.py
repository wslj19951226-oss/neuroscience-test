from brian2 import *
import matplotlib.pyplot as plt

start_scope()

# ===== 参数 =====
N_E = 80
N_I = 20
N_VIP = 10

tau = 10*ms
V_rest = -65*mV
V_reset = -65*mV
V_th = -50*mV

eqs = '''
dv/dt = (-(v - V_rest) + I)/tau : volt
I : volt
'''

# ===== 神经元 =====
E = NeuronGroup(N_E, eqs, threshold='v>V_th', reset='v=V_reset', method='exact')
I = NeuronGroup(N_I, eqs, threshold='v>V_th', reset='v=V_reset', method='exact')
VIP = NeuronGroup(N_VIP, eqs, threshold='v>V_th', reset='v=V_reset', method='exact')

E.v = V_rest
I.v = V_rest
VIP.v = V_rest

# ===== 输入 =====
E.I = 20*mV
I.I = 18*mV
VIP.I = 0*mV   # 🔥 先关掉 VIP

# ===== 突触 =====
S_EE = Synapses(E, E, on_pre='v_post += 1.5*mV')
S_EI = Synapses(E, I, on_pre='v_post += 1.5*mV')
S_IE = Synapses(I, E, on_pre='v_post -= 2.5*mV')

# VIP → I（关键）
S_VIP_I = Synapses(VIP, I, on_pre='v_post -= 2.0*mV')

S_EE.connect(p=0.1)
S_EI.connect(p=0.1)
S_IE.connect(p=0.1)
S_VIP_I.connect(p=0.3)

# ===== 记录 =====
M_E = SpikeMonitor(E)
M_I = SpikeMonitor(I)
M_VIP = SpikeMonitor(VIP)

# ===== 第一阶段：没有 VIP =====
run(300*ms)

# ===== 第二阶段：打开 VIP =====
VIP.I = 40*mV   # 🔥 激活 VIP
run(300*ms)

# ===== 画图 =====
plt.figure(figsize=(8,5))

plt.scatter(M_E.t/ms, M_E.i, s=5, label='E')
plt.scatter(M_I.t/ms, M_I.i + N_E, s=5, label='I')
plt.scatter(M_VIP.t/ms, M_VIP.i + N_E + N_I, s=5, label='VIP')

plt.axvline(x=300, color='red', linestyle='--', label='VIP ON')

plt.xlabel('Time (ms)')
plt.ylabel('Neuron index')
plt.legend()
plt.title('VIP disinhibition')

plt.show()
