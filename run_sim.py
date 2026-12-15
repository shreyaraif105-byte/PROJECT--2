import traci

traci.start(["sumo", "-c", "sumo/grid.sumocfg"])
for step in range(200):
    traci.simulationStep()
    if step % 50 == 0:
        print(step, "vehicles:", traci.vehicle.getIDCount())
traci.close()
