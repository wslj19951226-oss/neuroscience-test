from brian2 import *

start_scope()

tau = 10*ms

eqs = '''
dv/dt = (-(v + 65*mV) + I)/tau : volt
I : volt
'''

G = NeuronGroup(1, eqs,
                threshold='v > -50*mV',
                reset='v = -65*mV',
                method='exact')

G.v = -65*mV
G.I = 20*mV   # 🔥 关键：输入电流

M = StateMonitor(G, 'v', record=True)

run(100*ms)

plot(M.t/ms, M.v[0]/mV)
xlabel('Time (ms)')
ylabel('V (mV)')
show()