from brian2 import *
import matplotlib.pyplot as plt

start_scope()

tau = 10*ms
eqs = '''
dv/dt = (-(v + 65*mV) + I)/tau : volt
I : volt
'''

rates = []
inputs = range(0, 50, 5)

for I_val in inputs:
    G = NeuronGroup(1, eqs,
                    threshold='v > -50*mV',
                    reset='v = -65*mV',
                    method='exact')

    G.v = -65*mV
    G.I = I_val*mV

    M = SpikeMonitor(G)

    run(500*ms)

    rate = M.count[0] / 0.5  # Hz
    rates.append(rate)

plt.plot(inputs, rates, 'o-')
plt.xlabel('Input current')
plt.ylabel('Firing rate (Hz)')
plt.title('F-I curve')
plt.show()