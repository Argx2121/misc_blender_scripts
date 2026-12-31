import bpy
from bpy.types import Armature, Object

'''
This is a Blender script for [whatever you want]. 
Open this in Blenders Scripting window and select your characters rig in object mode, and then run the script.
'''

bone_names = \
    []


def rename_bones():
    obj: Object = bpy.context.selected_objects[0]
    arma: Armature = obj.data
    for bone, b in zip(arma.bones, bone_names):
        bone.name = b


def pull_bones():
    bone_names = []
    obj: Object = bpy.context.selected_objects[0]
    arma: Armature = obj.data
    for bone in arma.bones:
        bone_names.append(bone.name)
    print(bone_names)


if __name__ == "__main__":
    rename_bones()