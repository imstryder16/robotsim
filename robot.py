import pybullet as p

import time

import pybullet_data

p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -50)

plane = p.loadURDF("plane.urdf")

robot = p.loadURDF("r2d2.urdf", [0, 0, 1])

robot2 = p.loadURDF("r2d2.urdf", [1, 0, 1])


#p.loadURDF("cube.urdf", [2, 0, 1])

# Arm extension limits for the r2d2 model
arm_retracted = 0.0
arm_extended = -0.38
arm_target1 = arm_retracted
arm_target2 = arm_retracted
arm_force = 200

# Gripper limits for the r2d2 model
gripper_closed = 0.0
gripper_open = 0.54
gripper_target1 = gripper_closed
gripper_target2 = gripper_closed
gripper_force = 200

while True:
    p.stepSimulation()
    time.sleep(1/241)

    keys = p.getKeyboardEvents()

    vx1 = 0
    vy1 = 0
    vx2 = 0
    vy2 = 0
    speed1 = 0.4
    speed2 = 0.4

    # Robot 1 movement: arrow keys
    if keys.get(p.B3G_LEFT_ARROW, 0) & p.KEY_IS_DOWN:
        vx1 = -speed1
    if keys.get(p.B3G_RIGHT_ARROW, 0) & p.KEY_IS_DOWN:
        vx1 = speed1
    if keys.get(p.B3G_UP_ARROW, 0) & p.KEY_IS_DOWN:
        vy1 = speed1
    if keys.get(p.B3G_DOWN_ARROW, 0) & p.KEY_IS_DOWN:
        vy1 = -speed1

    # Robot 2 movement: WASD keys
    if keys.get(ord('a'), 0) & p.KEY_IS_DOWN:
        vx2 = -speed2
    if keys.get(ord('d'), 0) & p.KEY_IS_DOWN:
        vx2 = speed2
    if keys.get(ord('w'), 0) & p.KEY_IS_DOWN:
        vy2 = speed2
    if keys.get(ord('s'), 0) & p.KEY_IS_DOWN:
        vy2 = -speed2

    # Robot 1 arm control: E or 1 = extend, R or 2 = retract
    if keys.get(ord('e'), 0) & p.KEY_IS_DOWN or keys.get(ord('1'), 0) & p.KEY_IS_DOWN:
        arm_target1 = arm_extended
    if keys.get(ord('r'), 0) & p.KEY_IS_DOWN or keys.get(ord('2'), 0) & p.KEY_IS_DOWN:
        arm_target1 = arm_retracted

    # Robot 2 arm control: P or 3 = extend, O or 4 = retract
    if keys.get(ord('p'), 0) & p.KEY_IS_DOWN or keys.get(ord('3'), 0) & p.KEY_IS_DOWN:
        arm_target2 = arm_extended
    if keys.get(ord('o'), 0) & p.KEY_IS_DOWN or keys.get(ord('4'), 0) & p.KEY_IS_DOWN:
        arm_target2 = arm_retracted

    # Robot 1 gripper control: 5 = open, 6 = close
    if keys.get(ord('5'), 0) & p.KEY_IS_DOWN:
        gripper_target1 = gripper_open
    if keys.get(ord('6'), 0) & p.KEY_IS_DOWN:
        gripper_target1 = gripper_closed

    # Robot 2 gripper control: 7 = open, 8 = close
    if keys.get(ord('7'), 0) & p.KEY_IS_DOWN:
        gripper_target2 = gripper_open
    if keys.get(ord('8'), 0) & p.KEY_IS_DOWN:
        gripper_target2 = gripper_closed

    p.resetBaseVelocity(robot, linearVelocity=[vx1, vy1, 0])
    p.resetBaseVelocity(robot2, linearVelocity=[vx2, vy2, 0])

    p.setJointMotorControl2(robot, 8, p.POSITION_CONTROL, targetPosition=arm_target1, force=arm_force)
    p.setJointMotorControl2(robot2, 8, p.POSITION_CONTROL, targetPosition=arm_target2, force=arm_force)
    p.setJointMotorControl2(robot, 9, p.POSITION_CONTROL, targetPosition=gripper_target1, force=gripper_force)
    p.setJointMotorControl2(robot, 11, p.POSITION_CONTROL, targetPosition=gripper_target1, force=gripper_force)
    p.setJointMotorControl2(robot2, 9, p.POSITION_CONTROL, targetPosition=gripper_target2, force=gripper_force)
    p.setJointMotorControl2(robot2, 11, p.POSITION_CONTROL, targetPosition=gripper_target2, force=gripper_force)