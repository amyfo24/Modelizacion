import arcpy
import os
from arcpy import env #importa librerias de arcpy para
#no escribirlas en el codigo
#arcpy.env.workspace=env.workspace

env.workspace= r"C:\scripts\GISTPython\GISTPython\Data\City of Oleander.gbd"
#esta ruta puede varias dependiendo de donde se almacena el geodatabase

env.overwriteOutput=True
#siempre vamos a sobreescribir los datos.

fcName= "BC_Assoc_3H_Path" #fc es feature class: clase de indentidad- capa que representa puntos, lineas o poligonos.

gdbtemp= r"C:\scripts\GISTPython\GISTPython\MyExercises\Scratch\Temporary Storage.gbd" #esta sera la geodatabase de datos temporales.

fcBuffer= "SelectionBuffer" #nombre de la capa del buffer
output_buffer= os.path.join(gdbtemp,fcBuffer) # esta variable utiliza la funcion de join para unir la ruta con el nombre de la capa.
with arcpy.da.SearchCursor(fcName,["Shape_Length"]) as cursor: #[] es el campo que quiero recorrer
    for row in cursor: 
        drillLength = row[0]
