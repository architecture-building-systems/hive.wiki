# Overview

The workflow is described in terms of the components developed for each stage.

## Set Simulation Parameters
Import an .epw file and define the simulation period

![inputs](https://github.com/architecture-building-systems/hive/blob/master/repository_files/simulation_inputs.PNG)

#TODO:
* Replace the current makeshift setup with a single dedicated component.

## Add elements
The model may have **opaque** or **glazed** elements, each represented by a respective component. To create a new element, plug in a surface to the element component. Both the glazed and opaque element component output an object which describes the element's thermal performance. The glazed element component contains additional inputs necessary for solar gains calculations. These should be connected to the simulation component.

The thermal bridge object is already implemented, but a respective component has yet to be created.

![elements](https://github.com/architecture-building-systems/hive/blob/master/repository_files/elements.PNG)

#TODO:
* Add thermal bridge component
* Iron out all the bugs in radiation calculations
* Simplify inputs (specifically, radiation)

## Build Zone
This component takes all the inputs required to define the simulation zone. All the inputs are described in the [RC_BuildingSimulator](https://github.com/architecture-building-systems/RC_BuildingSimulator) repository. Two versions of the zone object exist: 

* **Zone1**: Reflects the zone as defined in the [master](https://github.com/architecture-building-systems/RC_BuildingSimulator) branch of RC_BuildingSimulator. Elements are defined by manually inputting total area and average U-value of walls and windows, respectively. 

* **Zone2**: Shown in the screenshot below, this is a modified version of Zone1 based on [nested_rc](https://github.com/architecture-building-systems/RC_BuildingSimulator/tree/nested_rc) branch of RC_BuildingSimulator. It allows the elements to be defined using element objects.

![zone](https://github.com/architecture-building-systems/hive/blob/master/repository_files/zone.PNG)

## Set Internal Gains
Internal gains are determined by occupancy profiles for different building types. The outputs (internal gains, occupancy) are used for energy and lighting calculations, respectively.
**Dependency:** CEA Toolbox
#TODO:
 * Convert this set of functions into a single grasshopper component

## Simulate
Return the indoor air temperature, heating and cooling energy the specified zone for the given outdoor temperature, solar and internal gains. Also simulates lighting load for the given illuminance profile. The initial mass needs to be specified.

There are currently two components:
* **Simulate hour**: Its main use is to replicate the python unit tests inside grasshopper. It is used in combination with the test master and slave components.
* **Simulate period**: Loops through lists of input data.


# New Developer Guide
For all future developers, here's [a handy set of tutorials to making Ladybug Components](https://www.youtube.com/playlist?list=PLkjfDmSc5Orxq-f_fbmu_HV4tE2ZPIdaC), by Mostapha Sadeghipour Roudsari. This approach is r Hive.

Developer wishlist:
 * Automatically save userobjects and python files to github folders similar to the Ladybug_Export Ladybug component.
 * Automatically detect changes to the main branch of RC_BuildingSimulator and update the BuildingPhysics, EmissionSystems and SupplySystems components.

-          Add ASF Design tool (Shading + PV) check with Joan.
-          Create new design cases (Amr)
-          Add Joan’s new radiation script

# Testing

* Check Inputs
  - [ ] _Check if incident irradiation corresponds to zone geometry_
  - [ ] _Check how solar gains are being calculated from incident irradiation_
  - [ ] _Check if Occupancy schedules and internal gains fall within a reasonable range_
  - [ ] _Check sensitivity of all inputs_

* Check results against Python model
  - [x] _Default building parameters should match those in Python model_ (the Grasshopper component includes the attribute g_windows.)
  - [x] _Replicate single-hour Python unit tests on GH model_
  - [ ] _Run simulation in Python using inputs from GH model. Assert results equal to grasshopper outputs_

* Usability
  - [ ] _Come up with use cases_
  - [ ] _Implement in assignment workflows_

# Feature Wishlist
 * Faster Irradiation simulation in Ladybug
 * Clean output component
 * Result visualisation within Rhino
 * Automatic recognition and implementatoin of updates to the python code.

# Python Compatibility
For maximum compatibility between the Python version and the RC tool, the classes for Building, Supply and emission systems each have their own component. When a new version of the building_physics.py, supply_system.py or emission_system.py is created, the code can be pasted in place of the old code in the corresponding Grasshopper user objects.
