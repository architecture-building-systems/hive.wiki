| Icon                                                                     | Name                    | ID             | Category | Subcategory    |
| ------------------------------------------------------------------------ | ----------------------- | -------------- | -------- | -------------- |
| ![icon](images/feature-description/energysystems_heatpump_airsource.png) | Heat pump Energy System | HeatPumpSimple | [hive]   | Energy Systems |


## Description

Calculates total consumed electricity of a simple heat pump, given a Coefficient of Performance, to meet heating energy demand.

## Inputs
| Name | ID   | Description                           | Type  |
| ---- | ---- | ------------------------------------- | ----- |
| Q_th | Q_th | Heating loads [kWh]                   | float |
| COP  | COP  | Coefficient of performance of COP [-] | float |


## Outputs
| Name | ID | Description                                             | Type  |
| ---- | -- | ------------------------------------------------------- | ----- |
| E    | E  | Electrity loads required to operate heat pump, in [kWh] | float |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.heatpumps.ghpy`
- Source: `src/Hive.Core/heatpumps/simple_hp.py`
