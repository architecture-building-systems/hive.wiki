| Icon                                                           | Name                           | ID                     | Category | Subcategory |
| -------------------------------------------------------------- | ------------------------------ | ---------------------- | -------- | ----------- |
| ![icon](images/feature-description/solar_PerformanceRatio.png) | Solar Performance Ratio Reader | PerformanceRatioReader | [hive]   | Solar       |


## Description

Converts a Solar Performance Ration Json to a numeric value

## Inputs
| Name                 | ID         | Description                                                                     | Type |
| -------------------- | ---------- | ------------------------------------------------------------------------------- | ---- |
| performance_scenario | perf_ratio | Scenario for performance ratio, like dirty roof, clean facade, shaded roof, etc | json |


## Outputs
| Name   | ID | Description                  | Type   |
| ------ | -- | ---------------------------- | ------ |
| output | o  | Performance ratio of surface | string |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.solar_tech.ghpy`
- Source: `src/Hive.Core/solar_tech/performance_ratio.py`
