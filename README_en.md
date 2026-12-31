# smabo-hardware  <!-- omit in toc --> 

*English / [日本語](./README.md)*

<p align="center">
  <img src="images/readme/assemble.gif" alt="smabo's parts snapping together" width="480"><br>
  <b>Print the parts and snap them together like blocks. No tools needed</b>
</p>

<p align="center">
  <img src="images/readme/robots.jpg" alt="Rebuild it as hands, a neck, a mobile robot, an arm or a navigation robot" width="880"><br>
  <b>Rebuild it as hands, a neck, a mobile robot, an arm or a navigation robot</b>
</p>

> **smabo** is a palm-sized smartphone robot: your phone becomes its face and sensors, and it snaps together like blocks without tools.
> This repository is the 3D-printable parts (STL / STEP) and their assembly. Build guides: [smabo-smartphone-robot.github.io/en](https://smabo-smartphone-robot.github.io/en/). Other repositories: [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot).

This repository holds
- the 3D models of smabo (stl, step)
- the assembly steps for each part

> [!NOTE]
> For the assembly steps of each part, see the [smabo site](https://smabo-smartphone-robot.github.io/en/).

# Contents <!-- omit in toc --> 

- [Parts made by scripts](#parts-made-by-scripts)
- [File list](#file-list)
  - [assembly](#assembly)
      - [smabo\_base.stl](#smabo_basestl)
  - [arm](#arm)
    - [sg90](#sg90)
      - [sg90\_1\_L.stl](#sg90_1_lstl)
      - [sg90\_1\_R.stl](#sg90_1_rstl)
      - [sg90\_2.stl](#sg90_2stl)
      - [sg90\_3\_concave.stl](#sg90_3_concavestl)
      - [sg90\_3\_convex.stl](#sg90_3_convexstl)
      - [sg90\_4\_concave.stl](#sg90_4_concavestl)
      - [sg90\_4\_convex.stl](#sg90_4_convexstl)
      - [sg90\_5\_concave.stl](#sg90_5_concavestl)
      - [sg90\_5\_convex.stl](#sg90_5_convexstl)
      - [sg90\_5\_hand.stl](#sg90_5_handstl)
  - [base](#base)
      - [base.stl](#basestl)
      - [base\_old.stl](#base_oldstl)
      - [bread\_board\_stopper.stl](#bread_board_stopperstl)
      - [bread\_board\_stopper\_bottom\_l.stl](#bread_board_stopper_bottom_lstl)
      - [bread\_board\_stopper\_bottom\_r.stl](#bread_board_stopper_bottom_rstl)
      - [cover\_back\_bread\_board.stl](#cover_back_bread_boardstl)
      - [half\_wall\_plate.stl](#half_wall_platestl)
      - [in\_base\_plate\_template.stl](#in_base_plate_templatestl)
      - [in\_base\_plate\_wire\_hole.stl](#in_base_plate_wire_holestl)
      - [mini\_bread\_board\_stand.stl](#mini_bread_board_standstl)
      - [padding\_plate.stl](#padding_platestl)
      - [pca9685\_stopper\_l.stl](#pca9685_stopper_lstl)
      - [pca9685\_stopper\_r\_bottom.stl](#pca9685_stopper_r_bottomstl)
      - [pca9685\_stopper\_r\_top.stl](#pca9685_stopper_r_topstl)
  - [battery\_box](#battery_box)
      - [mobile\_battery\_case\_partition.stl](#mobile_battery_case_partitionstl)
      - [mobile\_battery\_cover\_length\_plus\_15mm.stl](#mobile_battery_cover_length_plus_15mmstl)
      - [mobile\_battery\_cover\_length\_plus\_7.5mm.stl](#mobile_battery_cover_length_plus_75mmstl)
      - [mobile\_battery\_cover\_template.stl](#mobile_battery_cover_templatestl)
  - [camera](#camera)
    - [raspi\_camera](#raspi_camera)
      - [raspi\_camera\_stand\_bottom.stl](#raspi_camera_stand_bottomstl)
      - [raspi\_camera\_stand\_front.stl](#raspi_camera_stand_frontstl)
  - [hand](#hand)
    - [sg90](#sg90-1)
      - [arm\_hand.stl](#arm_handstl)
      - [sg90\_base.stl](#sg90_basestl)
      - [sg90\_plate\_1.stl](#sg90_plate_1stl)
      - [sg90\_plate\_2.stl](#sg90_plate_2stl)
  - [lidar](#lidar)
    - [a1m8](#a1m8)
      - [rp\_lidar\_a1\_stand.stl](#rp_lidar_a1_standstl)
    - [ld19](#ld19)
      - [ld19\_base.stl](#ld19_basestl)
      - [ld19\_stopper1.stl](#ld19_stopper1stl)
      - [ld19\_stopper2.stl](#ld19_stopper2stl)
  - [magsafe](#magsafe)
      - [cover\_magsage.stl](#cover_magsagestl)
  - [mobile\_robot](#mobile_robot)
    - [DG01D-E](#dg01d-e)
      - [DG01D-E\_stopper1\_L.stl](#dg01d-e_stopper1_lstl)
      - [DG01D-E\_stopper1\_R.stl](#dg01d-e_stopper1_rstl)
      - [DG01D-E\_stopper2\_LR.stl](#dg01d-e_stopper2_lrstl)
      - [DG1D-E\_bottom.stl](#dg1d-e_bottomstl)
    - [dc\_motor\_caster](#dc_motor_caster)
      - [dc\_motor\_caster.stl](#dc_motor_casterstl)
    - [tt\_motor](#tt_motor)
      - [tt\_motor\_bottom.stl](#tt_motor_bottomstl)
      - [tt\_motor\_stopper1.stl](#tt_motor_stopper1stl)
      - [tt\_motor\_stopper2\_LR.stl](#tt_motor_stopper2_lrstl)
  - [neck](#neck)
    - [mg996r](#mg996r)
      - [pan\_plate\_top.stl](#pan_plate_topstl)
      - [pan\_stand\_left.stl](#pan_stand_leftstl)
      - [pan\_stand\_right.stl](#pan_stand_rightstl)
      - [tilt\_holder\_bottom.stl](#tilt_holder_bottomstl)
      - [tilt\_holder\_side.stl](#tilt_holder_sidestl)
      - [tilt\_holder\_top.stl](#tilt_holder_topstl)
      - [tilt\_horn\_lid.stl](#tilt_horn_lidstl)
      - [tilt\_post.stl](#tilt_poststl)
  - [raspi](#raspi)
      - [poll\_25mm.stl](#poll_25mmstl)
      - [raspi\_stand.stl](#raspi_standstl)
      - [raspi\_stopper1.stl](#raspi_stopper1stl)
      - [raspi\_stopper2.stl](#raspi_stopper2stl)
      - [raspi\_top\_plate.stl](#raspi_top_platestl)
  - [smart\_phone](#smart_phone)
      - [cover\_smartphone\_base.stl](#cover_smartphone_basestl)
      - [smartphone\_long\_width\_75\_height\_11.stl](#smartphone_long_width_75_height_11stl)
      - [smartphone\_short\_width\_37\_height\_11.stl](#smartphone_short_width_37_height_11stl)
  - [template](#template)
      - [cover\_back\_depth\_5\_template.stl](#cover_back_depth_5_templatestl)
      - [cover\_back\_template.stl](#cover_back_templatestl)
      - [cover\_template.stl](#cover_templatestl)


# Parts made by scripts

Every part except the `_old` ones is made by the Python scripts in [cad/](cad/).
The scripts set every dimension as a number and write both STEP and STL.
See [cad/README.md](cad/README.md) for how to use them.

# File list

The files for each part.

## assembly

Models of assembled units.

#### smabo_base.stl

[📱 Open in the 3D viewer](stl/assembly/smabo_base.stl)

![smabo_base](images/assembly/smabo_base.jpg)

## arm

Components of the robot arm.

### sg90

Parts of the arm that uses SG90 servo motors.

#### sg90_1_L.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_1_L.stl)

![sg90_1_L](images/arm/sg90/sg90_1_L.jpg)

#### sg90_1_R.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_1_R.stl)

![sg90_1_R](images/arm/sg90/sg90_1_R.jpg)

#### sg90_2.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_2.stl)

![sg90_2](images/arm/sg90/sg90_2.jpg)

#### sg90_3_concave.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_3_concave.stl)

![sg90_3_concave](images/arm/sg90/sg90_3_concave.jpg)

#### sg90_3_convex.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_3_convex.stl)

![sg90_3_convex](images/arm/sg90/sg90_3_convex.jpg)

#### sg90_4_concave.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_4_concave.stl)

![sg90_4_concave](images/arm/sg90/sg90_4_concave.jpg)

#### sg90_4_convex.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_4_convex.stl)

![sg90_4_convex](images/arm/sg90/sg90_4_convex.jpg)

#### sg90_5_concave.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_5_concave.stl)

![sg90_5_concave](images/arm/sg90/sg90_5_concave.jpg)

#### sg90_5_convex.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_5_convex.stl)

![sg90_5_convex](images/arm/sg90/sg90_5_convex.jpg)

#### sg90_5_hand.stl

[📱 Open in the 3D viewer](stl/arm/sg90/sg90_5_hand.stl)

![sg90_5_hand](images/arm/sg90/sg90_5_hand.jpg)

## base

The robot's base.

#### base.stl

Print 4 of this part and snap them together into the box.

[📱 Open in the 3D viewer](stl/base/base.stl)

![base](images/base/base.jpg)

#### base_old.stl

[📱 Open in the 3D viewer](stl/base/base_old.stl)

![base_old](images/base/base_old.jpg)

#### bread_board_stopper.stl

[📱 Open in the 3D viewer](stl/base/bread_board_stopper.stl)

![bread_board_stopper](images/base/bread_board_stopper.jpg)

#### bread_board_stopper_bottom_l.stl

[📱 Open in the 3D viewer](stl/base/bread_board_stopper_bottom_l.stl)

![bread_board_stopper_bottom_l](images/base/bread_board_stopper_bottom_l.jpg)

#### bread_board_stopper_bottom_r.stl

[📱 Open in the 3D viewer](stl/base/bread_board_stopper_bottom_r.stl)

![bread_board_stopper_bottom_r](images/base/bread_board_stopper_bottom_r.jpg)

#### cover_back_bread_board.stl

[📱 Open in the 3D viewer](stl/base/cover_back_bread_board.stl)

![cover_back_bread_board](images/base/cover_back_bread_board.jpg)

#### half_wall_plate.stl

[📱 Open in the 3D viewer](stl/base/half_wall_plate.stl)

![half_wall_plate](images/base/half_wall_plate.jpg)

#### in_base_plate_template.stl

[📱 Open in the 3D viewer](stl/base/in_base_plate_template.stl)

![in_base_plate_template](images/base/in_base_plate_template.jpg)

#### in_base_plate_wire_hole.stl

[📱 Open in the 3D viewer](stl/base/in_base_plate_wire_hole.stl)

![in_base_plate_wire_hole](images/base/in_base_plate_wire_hole.jpg)

#### mini_bread_board_stand.stl

[📱 Open in the 3D viewer](stl/base/mini_bread_board_stand.stl)

![mini_bread_board_stand](images/base/mini_bread_board_stand.jpg)

#### padding_plate.stl

[📱 Open in the 3D viewer](stl/base/padding_plate.stl)

![padding_plate](images/base/padding_plate.jpg)

#### pca9685_stopper_l.stl

[📱 Open in the 3D viewer](stl/base/pca9685_stopper_l.stl)

![pca9685_stopper_l](images/base/pca9685_stopper_l.jpg)

#### pca9685_stopper_r_bottom.stl

[📱 Open in the 3D viewer](stl/base/pca9685_stopper_r_bottom.stl)

![pca9685_stopper_r_bottom](images/base/pca9685_stopper_r_bottom.jpg)

#### pca9685_stopper_r_top.stl

[📱 Open in the 3D viewer](stl/base/pca9685_stopper_r_top.stl)

![pca9685_stopper_r_top](images/base/pca9685_stopper_r_top.jpg)

## battery_box

Components of the battery box.

#### mobile_battery_case_partition.stl

[📱 Open in the 3D viewer](stl/battery_box/mobile_battery_case_partition.stl)

![mobile_battery_case_partition](images/battery_box/mobile_battery_case_partition.jpg)

#### mobile_battery_cover_length_plus_15mm.stl

[📱 Open in the 3D viewer](stl/battery_box/mobile_battery_cover_length_plus_15mm.stl)

![mobile_battery_cover_length_plus_15mm](images/battery_box/mobile_battery_cover_length_plus_15mm.jpg)

#### mobile_battery_cover_length_plus_7.5mm.stl

[📱 Open in the 3D viewer](stl/battery_box/mobile_battery_cover_length_plus_7.5mm.stl)

![mobile_battery_cover_length_plus_7.5mm](images/battery_box/mobile_battery_cover_length_plus_7.5mm.jpg)

#### mobile_battery_cover_template.stl

[📱 Open in the 3D viewer](stl/battery_box/mobile_battery_cover_template.stl)

![mobile_battery_cover_template](images/battery_box/mobile_battery_cover_template.jpg)

## camera

Components for camera modules.

### raspi_camera

Parts for the Raspberry Pi camera module.

#### raspi_camera_stand_bottom.stl

[📱 Open in the 3D viewer](stl/camera/raspi_camera/raspi_camera_stand_bottom.stl)

![raspi_camera_stand_bottom](images/camera/raspi_camera/raspi_camera_stand_bottom.jpg)

#### raspi_camera_stand_front.stl

[📱 Open in the 3D viewer](stl/camera/raspi_camera/raspi_camera_stand_front.stl)

![raspi_camera_stand_front](images/camera/raspi_camera/raspi_camera_stand_front.jpg)

## hand

Components of the robot hand.

### sg90

Parts of the hand that uses SG90 servo motors.

#### arm_hand.stl

[📱 Open in the 3D viewer](stl/hand/sg90/arm_hand.stl)

![arm_hand](images/hand/sg90/arm_hand.jpg)

#### sg90_base.stl

[📱 Open in the 3D viewer](stl/hand/sg90/sg90_base.stl)

![sg90_base](images/hand/sg90/sg90_base.jpg)

#### sg90_plate_1.stl

[📱 Open in the 3D viewer](stl/hand/sg90/sg90_plate_1.stl)

![sg90_plate_1](images/hand/sg90/sg90_plate_1.jpg)

#### sg90_plate_2.stl

[📱 Open in the 3D viewer](stl/hand/sg90/sg90_plate_2.stl)

![sg90_plate_2](images/hand/sg90/sg90_plate_2.jpg)

## lidar

Components for LiDAR sensors.

### a1m8

Parts for the RPLIDAR A1M8.

#### rp_lidar_a1_stand.stl

[📱 Open in the 3D viewer](stl/lidar/a1m8/rp_lidar_a1_stand.stl)

![rp_lidar_a1_stand](images/lidar/a1m8/rp_lidar_a1_stand.jpg)

### ld19

Parts for the LDROBOT LD19 LiDAR.

#### ld19_base.stl

[📱 Open in the 3D viewer](stl/lidar/ld19/ld19_base.stl)

![ld19_base](images/lidar/ld19/ld19_base.jpg)

#### ld19_stopper1.stl

[📱 Open in the 3D viewer](stl/lidar/ld19/ld19_stopper1.stl)

![ld19_stopper1](images/lidar/ld19/ld19_stopper1.jpg)

#### ld19_stopper2.stl

[📱 Open in the 3D viewer](stl/lidar/ld19/ld19_stopper2.stl)

![ld19_stopper2](images/lidar/ld19/ld19_stopper2.jpg)

## magsafe

Components of the MagSafe-compatible mount.

#### cover_magsage.stl

[📱 Open in the 3D viewer](stl/magsafe/cover_magsage.stl)

![cover_magsage](images/magsafe/cover_magsage.jpg)

## mobile_robot

Components of the mobile robot.

### DG01D-E

Parts for the DG01D-E gear motor.

#### DG01D-E_stopper1_L.stl

[📱 Open in the 3D viewer](stl/mobile_robot/DG01D-E/DG01D-E_stopper1_L.stl)

![DG01D-E_stopper1_L](images/mobile_robot/DG01D-E/DG01D-E_stopper1_L.jpg)

#### DG01D-E_stopper1_R.stl

[📱 Open in the 3D viewer](stl/mobile_robot/DG01D-E/DG01D-E_stopper1_R.stl)

![DG01D-E_stopper1_R](images/mobile_robot/DG01D-E/DG01D-E_stopper1_R.jpg)

#### DG01D-E_stopper2_LR.stl

[📱 Open in the 3D viewer](stl/mobile_robot/DG01D-E/DG01D-E_stopper2_LR.stl)

![DG01D-E_stopper2_LR](images/mobile_robot/DG01D-E/DG01D-E_stopper2_LR.jpg)

#### DG1D-E_bottom.stl

[📱 Open in the 3D viewer](stl/mobile_robot/DG01D-E/DG1D-E_bottom.stl)

![DG1D-E_bottom](images/mobile_robot/DG01D-E/DG1D-E_bottom.jpg)

### dc_motor_caster

A caster for the DC motor drive base.

#### dc_motor_caster.stl

[📱 Open in the 3D viewer](stl/mobile_robot/dc_motor_caster.stl)

![dc_motor_caster](images/mobile_robot/dc_motor_caster.jpg)

### tt_motor

Parts for the TT motor.

#### tt_motor_bottom.stl

[📱 Open in the 3D viewer](stl/mobile_robot/tt_motor/tt_motor_bottom.stl)

![tt_motor_bottom](images/mobile_robot/tt_motor/tt_motor_bottom.jpg)

#### tt_motor_stopper1.stl

[📱 Open in the 3D viewer](stl/mobile_robot/tt_motor/tt_motor_stopper1.stl)

![tt_motor_stopper1](images/mobile_robot/tt_motor/tt_motor_stopper1.jpg)

#### tt_motor_stopper2_LR.stl

[📱 Open in the 3D viewer](stl/mobile_robot/tt_motor/tt_motor_stopper2_LR.stl)

![tt_motor_stopper2_LR](images/mobile_robot/tt_motor/tt_motor_stopper2_LR.jpg)

## neck

Components of the pan-tilt (head rotation) mechanism.

### mg996r

Parts for the MG996R servo motor.

#### pan_plate_top.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/pan_plate_top.stl)

![pan_plate_top](images/neck/mg996r/pan_plate_top.jpg)

#### pan_stand_left.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/pan_stand_left.stl)

![pan_stand_left](images/neck/mg996r/pan_stand_left.jpg)

#### pan_stand_right.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/pan_stand_right.stl)

![pan_stand_right](images/neck/mg996r/pan_stand_right.jpg)

#### tilt_holder_bottom.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/tilt_holder_bottom.stl)

![tilt_holder_bottom](images/neck/mg996r/tilt_holder_bottom.jpg)

#### tilt_holder_side.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/tilt_holder_side.stl)

![tilt_holder_side](images/neck/mg996r/tilt_holder_side.jpg)

#### tilt_holder_top.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/tilt_holder_top.stl)

![tilt_holder_top](images/neck/mg996r/tilt_holder_top.jpg)

#### tilt_horn_lid.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/tilt_horn_lid.stl)

![tilt_horn_lid](images/neck/mg996r/tilt_horn_lid.jpg)

#### tilt_post.stl

[📱 Open in the 3D viewer](stl/neck/mg996r/tilt_post.stl)

![tilt_post](images/neck/mg996r/tilt_post.jpg)

## raspi

Components for the Raspberry Pi.

#### poll_25mm.stl

[📱 Open in the 3D viewer](stl/raspi/poll_25mm.stl)

![poll_25mm](images/raspi/poll_25mm.jpg)

#### raspi_stand.stl

[📱 Open in the 3D viewer](stl/raspi/raspi_stand.stl)

![raspi_stand](images/raspi/raspi_stand.jpg)

#### raspi_stopper1.stl

[📱 Open in the 3D viewer](stl/raspi/raspi_stopper1.stl)

![raspi_stopper1](images/raspi/raspi_stopper1.jpg)

#### raspi_stopper2.stl

[📱 Open in the 3D viewer](stl/raspi/raspi_stopper2.stl)

![raspi_stopper2](images/raspi/raspi_stopper2.jpg)

#### raspi_top_plate.stl

[📱 Open in the 3D viewer](stl/raspi/raspi_top_plate.stl)

![raspi_top_plate](images/raspi/raspi_top_plate.jpg)

## smart_phone

Components of the smartphone mount.

#### cover_smartphone_base.stl

[📱 Open in the 3D viewer](stl/smart_phone/cover_smartphone_base.stl)

![cover_smartphone_base](images/smart_phone/cover_smartphone_base.jpg)

#### smartphone_long_width_75_height_11.stl

[📱 Open in the 3D viewer](stl/smart_phone/smartphone_long_width_75_height_11.stl)

![smartphone_long_width_75_height_11](images/smart_phone/smartphone_long_width_75_height_11.jpg)

#### smartphone_short_width_37_height_11.stl

[📱 Open in the 3D viewer](stl/smart_phone/smartphone_short_width_37_height_11.stl)

![smartphone_short_width_37_height_11](images/smart_phone/smartphone_short_width_37_height_11.jpg)

## template

Templates and general-purpose parts.

#### cover_back_depth_5_template.stl

[📱 Open in the 3D viewer](stl/template/cover_back_depth_5_template.stl)

![cover_back_depth_5_template](images/template/cover_back_depth_5_template.jpg)

#### cover_back_template.stl

[📱 Open in the 3D viewer](stl/template/cover_back_template.stl)

![cover_back_template](images/template/cover_back_template.jpg)

#### cover_template.stl

[📱 Open in the 3D viewer](stl/template/cover_template.stl)

![cover_template](images/template/cover_template.jpg)



