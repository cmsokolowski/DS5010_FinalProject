import os
import time
import System
import Rhino
import scriptcontext as sc
import Grasshopper
from Grasshopper.Kernel.Special import GH_NumberSlider
from System.Drawing.Imaging import ImageFormat

folder = r"C:\Users\ChrisCorp\Desktop\ds5010\Final_Project\pics"
slider_name = "minute_slider"
width = 640
height = 360

ghdoc = Grasshopper.Instances.ActiveCanvas.Document
if ghdoc is None:
    raise Exception("Open Grasshopper and make this definition the active canvas.")

slider = None
for obj in ghdoc.Objects:
    if isinstance(obj, GH_NumberSlider) and obj.NickName == slider_name:
        slider = obj
        break

if slider is None:
    raise Exception("Could not find slider named '{}'".format(slider_name))

view = sc.doc.Views.ActiveView
if view is None:
    raise Exception("No active Rhino view.")

if not os.path.exists(folder):
    os.makedirs(folder)

cap = Rhino.Display.ViewCapture()
cap.Width = width
cap.Height = height
cap.ScaleScreenItems = False
cap.DrawAxes = False
cap.DrawGrid = False
cap.DrawGridAxes = False
cap.TransparentBackground = True

min_i = int(slider.Slider.Minimum)
max_i = int(slider.Slider.Maximum)

for i in range(min_i, max_i + 1):
    slider.SetSliderValue(System.Decimal(i))
    ghdoc.NewSolution(False)
    Rhino.RhinoApp.Wait()
    time.sleep(0.2)

    bmp = cap.CaptureToBitmap(view)
    if bmp is None:
        print("Capture failed at row", i)
        continue

    path = os.path.join(folder, "frame_{:04d}.png".format(i))
    bmp.Save(path, ImageFormat.Png)
    print("Saved:", path)

print("Done.")