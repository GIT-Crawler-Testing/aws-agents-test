"""CrewAI agents and tools inventory.

Demonstrates agents with associated tools, standalone orphan tools,
standalone orphan agents without any associated tools, and an orphan LLM model.
"""

from crewai import Agent, Crew, Task
from crewai.tools import tool
from langchain_openai import ChatOpenAI


# ---------------------------------------------------------------------------
# Models (Orphan - not associated with any agent)
# ---------------------------------------------------------------------------

llm_gpt4o = ChatOpenAI(model="gpt-4o", temperature=0.1)


# ---------------------------------------------------------------------------
# Tools (Associated & Orphan)
# ---------------------------------------------------------------------------

@tool("Quantum Entropy Analyzer")
def quantum_entropy_analyzer(seed_data: str) -> str:
    """Analyzes entropy distribution in quantum encryption key seeds."""
    return f"Entropy score for {len(seed_data)} bytes: 0.9998 (High Confidence)"


@tool("Orbital Drift Calculator")
def orbital_drift_calculator(satellite_id: str, epoch_time: float) -> str:
    """Calculates orbital drift and station-keeping delta-v requirements."""
    return f"Satellite {satellite_id} drift at epoch {epoch_time}: 0.0012 deg/day"


@tool("Geo Seismic Anomaly Detector")
def geo_seismic_anomaly_detector(sensor_feed: str) -> str:
    """Detects seismic anomalies across distributed ground telemetry nodes."""
    return f"Seismic scan on feed '{sensor_feed}': Baseline normal, no micro-tremors detected"


@tool("Optical Fiber Dispersion Estimator")
def optical_fiber_dispersion_estimator(wavelength_nm: float, span_km: float) -> str:
    """Estimates chromatic dispersion and signal degradation across optical spans."""
    return f"Dispersion at {wavelength_nm} nm over {span_km} km span: 17.2 ps/(nm*km)"


# ---------------------------------------------------------------------------
# Agents with Associated Tools (2 agents)
# ---------------------------------------------------------------------------

quantum_safe_cryptographer = Agent(
    role="Quantum-Safe Cryptographer",
    goal="Evaluate and implement post-quantum cryptographic algorithms and key exchange protocols",
    backstory="Specialist in lattice-based cryptography, NIST PQC standards, and quantum entropy verification.",
    tools=[],
)

satellite_telemetry_processor = Agent(
    role="Satellite Telemetry Processor",
    goal="Ingest, validate, and compute orbital trajectories from constellation telemetry streams",
    backstory="Aerospace software engineer specializing in low-Earth-orbit telemetry and ephemeris analysis.",
    tools=[orbital_drift_calculator],
)


# ---------------------------------------------------------------------------
# Orphan Agents - No Associated Tools (3 agents)
# ---------------------------------------------------------------------------

firmware_integrity_verifier = Agent(
    role="Firmware Integrity Verifier",
    goal="Audit microcode and bootloader signatures against hardware trust roots",
    backstory="Embedded systems security analyst dedicated to detecting supply-chain hardware tampering.",
    tools=[],
)

subsea_cable_latency_monitor = Agent(
    role="Subsea Cable Latency Monitor",
    goal="Track trans-oceanic fiber route latencies and identify degradation anomalies",
    backstory="Global telecommunications engineer with expertise in undersea repeaters and DWDM routing.",
    tools=[],
)

grid_frequency_stabilizer = Agent(
    role="Grid Frequency Stabilizer",
    goal="Monitor synchronous power grid frequency deviations and coordinate load-shedding alerts",
    backstory="Industrial control systems expert focused on smart grid SCADA telemetry and frequency regulation.",
    tools=[],
)


# ---------------------------------------------------------------------------
# Crew Assembly
# ---------------------------------------------------------------------------

all_custom_agents = [
    quantum_safe_cryptographer,
    satellite_telemetry_processor,
    firmware_integrity_verifier,
    subsea_cable_latency_monitor,
    grid_frequency_stabilizer,
]

sample_audit_task = Task(
    description="Perform a comprehensive security and telemetry posture assessment across quantum, aerospace, and critical infrastructure domains.",
    expected_output="A structured report detailing findings from all operational domains.",
    agent=quantum_safe_cryptographer,
)

custom_crew = Crew(
    agents=all_custom_agents,
    tasks=[sample_audit_task],
    verbose=True,
)

if __name__ == "__main__":
    print(custom_crew.kickoff())
