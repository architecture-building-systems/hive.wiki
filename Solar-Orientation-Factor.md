| Icon                                                            | Name                     | ID                | Category | Subcategory |
| --------------------------------------------------------------- | ------------------------ | ----------------- | -------- | ----------- |
| ![icon](images/feature-description/solar_OrientationFactor.png) | Solar Orientation Factor | OrientationFactor | [hive]   | Solar       |


## Description

Solar orientation factor of a surface

## Inputs
| Name     | ID       | Description                                       | Type  |
| -------- | -------- | ------------------------------------------------- | ----- |
| G_flat   | G_flat   | Global irradiation, i.e. on the flat, in [kWh/m2] | float |
| G_angled | G_angled | Irradiation on an angle in [kWh/m2]               | float |


## Outputs
| Name | ID | Description                                  | Type  |
| ---- | -- | -------------------------------------------- | ----- |
| OF   | OF | Orientation factor as a fraction [0.0, >1.0] | float |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.solar_tech.ghpy`
- Source: `src/Hive.Core/solar_tech/orientation_factor.py`
