import bpy
from bpy.types import Armature, Object

'''
This is a Blender script for Sonic 4 Ep 2 Tails. 
Open this in Blenders Scripting window and select your Characters rig in object mode, and then run the script.
'''

bone_names = \
    ['Root', 'Reference01', 'Hips',
     'Spine', 'Spine1', 'Neck', 'Head',
     'LeftEar', 'RightEar', 'FringeUp', 'FringeMiddle', 'FringeLow',
     'LeftEyebrowInner', 'LeftEyebrowMiddle', 'LeftEyebrowOuter',
     'RightEyebrowInner', 'RightEyebrowMiddle', 'RightEyebrowOuter',
     'Eyelid',
     'LeftEyelidUp', 'LeftEyelidCornerInnerUp', 'LeftEyelidMiddleUp', 'LeftEyelidCornerOuterUp', 'LeftEyelidCreaseUp',
     'RightEyelidUp', 'RightEyelidCornerInnerUp', 'RightEyelidMiddleUp', 'RightEyelidCornerOuterUp', 'RightEyelidCreaseUp',
     'LeftEyelidCornerInnerLow', 'LeftEyelidMiddleLow', 'LeftEyelidMiddleCreaseLow', 'LeftEyelidCornerOuterLow',
     'RightEyelidCornerInnerLow', 'RightEyelidMiddleLow', 'RightEyelidMiddleCreaseLow', 'RightEyelidCornerOuterLow',
     'Mouth', 'MouthUp', 'MouthUpMiddle', 'LeftMouthUpCorner', 'RightMouthUpCorner', 'Nose',
     'MouthLow', 'MouthLowMiddle', 'LeftMouthLowCorner', 'RightMouthLowCorner',
     'LeftMouthFluff', 'RightMouthFluff', 'LeftMouthCheek', 'RightMouthCheek', 'Eyes',
     'LeftShoulder', 'LeftArm', 'LeftForeArm', 'LeftHand',
     'LeftHandThumb1', 'LeftHandThumb2', 'LeftHandThumb3',
     'LeftHandIndex1', 'LeftHandIndex2', 'LeftHandIndex3',
     'LeftHandMiddle1', 'LeftHandMiddle2', 'LeftHandMiddle3',
     'LeftHandRing1', 'LeftHandRing2', 'LeftHandRing3',
     'LeftHandPinky1', 'LeftHandPinky2', 'LeftHandPinky3',
     'LeftHandAttach', 'LeftArmCuff', 'LeftElbow',
     'RightShoulder', 'RightArm', 'RightForeArm', 'RightHand',
     'RightHandThumb1', 'RightHandThumb2', 'RightHandThumb3',
     'RightHandIndex1', 'RightHandIndex2', 'RightHandIndex3',
     'RightHandMiddle1', 'RightHandMiddle2', 'RightHandMiddle3',
     'RightHandRing1', 'RightHandRing2', 'RightHandRing3',
     'RightHandPinky1', 'RightHandPinky2', 'RightHandPinky3',
     'RightHandAttach', 'RightArmCuff', 'RightElbow',
     'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToe', 'LeftLegCuff', 'LeftKnee',
     'RightUpLeg', 'RightLeg', 'RightFoot', 'RightToe', 'RightLegCuff', 'RightKnee',
     'LeftTail', 'LeftTail1', 'LeftTail2', 'LeftTail3', 'LeftTail4',
     'RightTail', 'RightTail1', 'RightTail2', 'RightTail3', 'RightTail4',
     'MeshNothing', 'MeshNothing1', 'MeshNothing2', 'MeshMouth', 'MeshMostThings']


def rename_bones():
    obj: Object = bpy.context.selected_objects[0]
    arma: Armature = obj.data
    for bone, b in zip(arma.bones, bone_names):
        bone.name = b


if __name__ == "__main__":
    rename_bones()