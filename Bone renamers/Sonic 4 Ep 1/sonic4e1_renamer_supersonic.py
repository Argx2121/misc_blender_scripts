import bpy
from bpy.types import Armature, Object

'''
This is a Blender script for Sonic 4 Ep 1 Super Sonic. 
Open this in Blenders Scripting window and select your Characters rig in object mode, and then run the script.
Please note this won't work correctly on the low poly ino version.
'''

bone_names = \
    ['Root', 'Reference01', 'Hips',
     'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToe', 'LeftLegCuff', 'LeftKnee',
     'RightUpLeg', 'RightLeg', 'RightFoot', 'RightToe', 'RightLegCuff', 'RightKnee',
     'Tail', 'Tail1', 'Spine', 'Spine1', 'Neck', 'Head',
     'LeftHighHair', 'LeftHighHair1', 'RightHighHair', 'RightHighHair1',
     'LeftLowHair', 'LeftLowHair1', 'RightLowHair', 'RightLowHair1',
     'TopHair', 'TopHair1', 'LowHair', 'LowHair1',
     'Mouth',
     'RightMouthCorner', 'MouthDown', 'LeftMouthCorner', 'MouthUp', 'CenterEyebrow',
     'LeftEar', 'Nose', 'RightEar', 'LeftEyebrow', 'RightEyebrow',
     'Eyelid',
     'LeftEyelidMiddleLow', 'LeftEyelidCornerLow', 'MiddleEyelidLow', 'MiddleEyelidUp',
     'RightEyelidMiddleUp', 'RightEyelidMiddleLow', 'LeftEyelidMiddleUp', 'LeftEyelid',
     'RightEyelidCornerLow', 'RightEyelid', 'LeftEyelidCornerUp', 'RightEyelidCornerUp',
     'LeftShoulder', 'LeftArm', 'LeftElbow', 'LeftForeArm', 'LeftArmCuff', 'LeftHand',
     'LeftHandThumb1', 'LeftHandThumb2', 'LeftHandThumb3',
     'LeftHandIndex1', 'LeftHandIndex2', 'LeftHandIndex3',
     'LeftHandMiddle1', 'LeftHandMiddle2', 'LeftHandMiddle3',
     'LeftHandRing1', 'LeftHandRing2', 'LeftHandRing3',
     'LeftHandPinky1', 'LeftHandPinky2', 'LeftHandPinky3',
     'RightShoulder', 'RightArm', 'RightForeArm', 'RightHand',
     'RightHandThumb1', 'RightHandThumb2', 'RightHandThumb3',
     'RightHandIndex1', 'RightHandIndex2', 'RightHandIndex3',
     'RightHandMiddle1', 'RightHandMiddle2', 'RightHandMiddle3',
     'RightHandRing1', 'RightHandRing2', 'RightHandRing3',
     'RightHandPinky1', 'RightHandPinky2', 'RightHandPinky3',
     'RightArmCuff', 'RightElbow',
     'LeftBodyQuill', 'RightBodyQuill',
     'MeshMouth', 'MeshBody', 'MeshEyelids', 'MeshEyes', 'MeshExtremities']


def rename_bones():
    obj: Object = bpy.context.selected_objects[0]
    arma: Armature = obj.data
    for bone, b in zip(arma.bones, bone_names):
        bone.name = b


if __name__ == "__main__":
    rename_bones()