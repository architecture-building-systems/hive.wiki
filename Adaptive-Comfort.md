| Icon                                                     | Name             | ID              | Category | Subcategory |
| -------------------------------------------------------- | ---------------- | --------------- | -------- | ----------- |
| ![icon](images/feature-description/adaptive_comfort.png) | Adaptive Comfort | AdaptiveComfort | [hive]   | Demand      |


## Description

Monthly adaptive thermal comfort temperature as a function of ambient air temperature. Source: PLEA Notes 3 - Thermal Comfort. Auliciems and Szokolay 2007.

## Inputs
| Name                    | ID  | Description                                     | Type  |
| ----------------------- | --- | ----------------------------------------------- | ----- |
| Monthly air temperature | T_m | Average monthly ambient air temperature in ÃÂ°C. | float |


## Outputs
| Name                             | ID      | Description                                                                          | Type  |
| -------------------------------- | ------- | ------------------------------------------------------------------------------------ | ----- |
| Monthly thermal comfort          | T_n     | Monthly mean adaptive thermal comfort temperature in ÃÂ°C.                            | float |
| Monthly comfort, 80% upper bound | T_n80ub | Monthly adaptive thermal comfort temperature in ÃÂ°C (upper bound of 80% acceptance). | float |
| Monthly comfort, 80% lower bound | T_n80lb | Monthly adaptive thermal comfort temperature in ÃÂ°C (lower bound of 80% acceptance). | float |
| Monthly comfort, 90% upper bound | T_n90ub | Monthly adaptive thermal comfort temperature in ÃÂ°C (upper bound of 90% acceptance). | float |
| Monthly comfort, 90% lower bound | T_n90lb | Monthly adaptive thermal comfort temperature in ÃÂ°C (lower bound of 90% acceptance). | float |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.sia380.ghpy`
- Source: `src/Hive.Core/sia380/adaptive_comfort.py`
