# Overview

The workflow is described in terms of the components developed for each stage.

## 1. Set Simulation Parameters
Import an .epw file and define the simulation period

![inputs](https://github.com/architecture-building-systems/hive/blob/master/repository_files/simulation_inputs.PNG)

#TODO:
* Replace the current makeshift setup with a single dedicated component.

## 2. Add elements
The model may have **opaque** or **glazed** elements, each represented by a respective component. To create a new element, plug in a surface to the element component. Both the glazed and opaque element component output an object which describes the element's thermal performance. The glazed element component contains additional inputs necessary for solar gains calculations. These should be connected to the simulation component.

The thermal bridge object is already implemented, but a respective component has yet to be created.

![elements](https://github.com/architecture-building-systems/hive/blob/master/repository_files/elements.PNG)

#TODO:
* Add thermal bridge component
* Iron out all the bugs in radiation calculations
* Simplify inputs (specifically, radiation)

## 3. Build Zone
This component takes all the inputs required to define the simulation zone. All the inputs are described in the [RC_BuildingSimulator](https://github.com/architecture-building-systems/RC_BuildingSimulator) repository. Two versions of the zone object exist: 
* **Zone1**: Reflects the zone as defined in the [master branch of RC_BuildingSimulator](https://github.com/architecture-building-systems/RC_BuildingSimulator)
* **Zone2**:

![zone](https://github.com/architecture-building-systems/hive/blob/master/repository_files/zone.PNG)

### Run simulation


Parameters otherwise defined:

3. Initial mass temperature
4. Internal gains 
5. Occupancy
# New Developer Guide
First off, for all Oasys developers, here's [a handy set of tutorials to making Ladybug Components](https://www.youtube.com/playlist?list=PLkjfDmSc5Orxq-f_fbmu_HV4tE2ZPIdaC), by Mostapha Sadeghipour Roudsari. This is used as a guide for the Oasys components.

Developer wishlist:
 * Automatically save userobjects and python files to github folders similar to the Ladybug_Export Ladybug component.
 * Automatically detect changes to the main branch of RC_BuildingSimulator and update the BuildingPhysics, EmissionSystems and SupplySystems components.



## 4. Results visualisation and export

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
