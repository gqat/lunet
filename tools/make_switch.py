"""Splits the MX switch from kiswitch (CC BY-SA 4.0) into parts for the renders: build/sw_*.stl"""
import cadquery as cq
from design import *
v=cq.importers.importStep(str(HW/"lib/3dmodels/SW_Cherry_MX_PCB.stp")).solids().vals()
for n,ix in (("base",(0,)),("topo",(1,)),("haste",(2,)),("metal",(3,4,5))):
    cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound([v[i] for i in ix])),str(ROOT/f"build/sw_{n}.stl"),tolerance=.1 if n=="metal" else .02,angularTolerance=.5 if n=="metal" else .15)
