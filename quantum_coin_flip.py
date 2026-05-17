from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from numpy import pi

# Quantum Coin Flip — IBM Quantum
# Author: Ilker GULER — github.com/igulernavy
# ETH Zürich IBM Quantum Network

# Connect to IBM Quantum (uses saved account)
service = QiskitRuntimeService()
backend = service.least_busy(simulator=False, operational=True)
print(f"Backend: {backend.name}")

# Build circuit — quantum coin flip (superposition via RZ-SX-RZ)
qreg_q = QuantumRegister(1, 'q')
creg_c = ClassicalRegister(1, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)

circuit.rz(pi / 2, qreg_q[0])
circuit.sx(qreg_q[0])
circuit.rz(pi / 2, qreg_q[0])
circuit.measure(qreg_q[0], creg_c[0])

# Transpile for target backend
pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_circuit = pm.run(circuit)

# Run on real quantum hardware
sampler = Sampler(backend)
job = sampler.run([isa_circuit], shots=1024)
print(f"Job ID: {job.job_id()}")
print("Waiting for results...")

result = job.result()
counts = result[0].data.c.get_counts()
total = sum(counts.values())

print(f"\nResults from {backend.name} (1024 shots):")
for state, count in sorted(counts.items()):
    print(f"  {state} → {count} times ({count/total*100:.1f}%)")
