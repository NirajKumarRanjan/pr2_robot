#!usr/bin/env python
import rospy, math
from std_msgs.msg import Float32
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist, Vector3
from nav_msgs.msg import Odometry
from tf.transformations import euler_from_quaternion

front_range = Float32(data = 0.0)
left_range = Float32(data = 0.0)
right_range = Float32(data = 0.0)
angle_r = Float32(data = 0.0)
error_sum = Float32(data = 0.0)
pose_xr = Float32(data = 0.0)
pose_yr = Float32(data = 0.0)

def callback_odom(odom_val):
    (roll, pitch, yaw) = euler_from_quaternion([odom_val.pose.pose.orientation.x, 
    odom_val.pose.pose.orientation.y, odom_val.pose.pose.orientation.z, 
    odom_val.pose.pose.orientation.w])
    rospy.loginfo(f"yaw angle: {yaw}")
    angle_r.data = yaw
    pose_xr.data = odom_val.pose.pose.position.x
    pose_yr.data = odom_val.pose.pose.position.y

def callback_laser(laser_val):
    rospy.loginfo(f"left {laser_val.ranges[719]}, front {laser_val.ranges[360]}, right {laser_val.ranges[0]}")
    front_range.data = laser_val.ranges[360]
    left_range.data = laser_val.ranges[719]
    right_range.data = laser_val.ranges[0]

def pid_control(desired, current, kp, ki, a):

    error = desired - current
    if a == 1:
        if error > math.pi:
            error -= 2*math.pi
        if error < -math.pi:
            error += 2*math.pi
    error_sum.data +=error
    control_input = kp*error + ki*error_sum.data
    return control_input

def turtlebot_mov():
    rospy.init_node('turtle_nav', anonymous=True)
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rospy.Subscriber('/kobuki/laser/scan', LaserScan, callback_laser)
    rospy.Subscriber('/odom',Odometry, callback_odom)
    velocity_vector = Twist(linear = Vector3(0.0,0.0,0.0), angular = Vector3(0.0,0.0,0.0))
    rate = 10
    angle_d = 0.0*(math.pi)
    pose_xd = 3.8
    pose_yd = -0.0
    radius_sum = 0.0
    kp_a = 1.75
    ki_a = 0.01
    r = rospy.Rate(rate)
    while True:
        angle_d = math.atan2(pose_yd - pose_yr.data, pose_xd - pose_xr.data)
        rospy.loginfo(f"desired angle {angle_d}")
        radius = math.sqrt((pose_yd - pose_yr.data)**2 + (pose_xd - pose_xr.data)**2)
        o_z = pid_control(angle_d, angle_r.data, kp_a, ki_a, 1)
        # if front_range.data >= 0.7:
        #     if angle_d - angle_r.data < 0.001:
        #         v_x = 0.1
        #         angle_d = 0.0
        #     else:
        #         v_x = 0.0
        #         angle_d = 0.0
        # else:
        #     v_x = 0.0
        #     if left_range.data < right_range.data:
        #         angle_d = -0.5*math.pi
        #     else:
        #         angle_d = 0.5*math.pi
        radius_sum +=radius
        v_x = 0.5*radius + 0.0*radius_sum
        velocity_vector.linear = Vector3(v_x,0.0,0.0)
        velocity_vector.angular = Vector3(0.0,0.0,o_z)
        pub.publish(velocity_vector)
        r.sleep()

if __name__ == '__main__':
    try:
        turtlebot_mov()
    except rospy.ROSInterruptException:
        pass