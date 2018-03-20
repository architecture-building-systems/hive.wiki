The model may have **opaque** or **glazed** elements, each represented by a respective component. To create a new element, plug in a surface to the element component. Both the glazed and opaque element component output an object which describes the element's thermal performance. The glazed element component contains additional inputs necessary for solar gains calculations. These should be connected to the simulation component.

The thermal bridge object is already implemented, but a respective component has yet to be created.

![elements](https://github.com/architecture-building-systems/hive/blob/master/repository_files/elements.PNG)

#TODO:
* Add thermal bridge component
* Iron out all the bugs in radiation calculations
* Simplify inputs (specifically, radiation)
