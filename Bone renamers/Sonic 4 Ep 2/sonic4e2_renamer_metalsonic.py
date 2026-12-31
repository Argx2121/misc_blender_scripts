import bpy
from bpy.types import Armature, Object

'''
This is a Blender script for Sonic 4 Ep 2 Metal Sonic. 
Open this in Blenders Scripting window and select your Characters rig in object mode, and then run the script.
'''

bone_names = \
    ['Root', 'Reference01', 'Hips',
     'Spine',
     'LeftShoulder', 'LeftArm', 'LeftArm1', 'LeftForeArm', 'LeftHand',
     'LeftHandThumb1', 'LeftHandThumb2',
     'LeftHandIndex1', 'LeftHandIndex2', 'LeftHandIndex3',
     'LeftHandMiddle1', 'LeftHandMiddle2', 'LeftHandMiddle3',
     'LeftHandRing1', 'LeftHandRing2', 'LeftHandRing3',
     'LeftHandPinky1', 'LeftHandPinky2', 'LeftHandPinky3',
     'LeftShoulderPad',
     'RightShoulder', 'RightArm', 'RightArm1', 'RightForeArm', 'RightHand',
     'RightHandThumb1', 'RightHandThumb2',
     'LeftHandIndex1', 'RightHandIndex2', 'RightHandIndex3',
     'RightHandMiddle1', 'RightHandMiddle2', 'RightHandMiddle3',
     'RightHandRing1', 'RightHandRing2', 'RightHandRing3',
     'RightHandPinky1', 'RightHandPinky2', 'RightHandPinky3',
     'RightShoulderPad',
     'Head', 'LeftEye', 'RightEye', 'HeadCap', 'RightHeadQuill', 'LeftHeadQuill', 'TopHeadQuill',
     'JetFrontAttach', 'JetBackAttach',
     'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToe', 'LeftHeel',
     'RightUpLeg', 'RightLeg', 'RightFoot', 'RightToe', 'RightHeel',
     'MeshMostThings']


def rename_bones():
    obj: Object = bpy.context.selected_objects[0]
    arma: Armature = obj.data
    for bone, b in zip(arma.bones, bone_names):
        bone.name = b


if __name__ == "__main__":
    rename_bones()