#!usr/bin/env python
import rospy
import math
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist, Vector3
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from tf.transformations import euler_from_quaternion

angle_r = Float32(data = 0.0)
pose_x = Float32(data = 0.0)


def callback_laser(sensor_laser):
    rospy.loginfo(f"range: {sensor_laser.ranges[360]} ")
    # rospy.loginfo(sensor_laser.ranges[360])
    # rospy.loginfo('obstacle in the left is at ')
    # rospy.loginfo(sensor_laser.ranges[719])
    # rospy.loginfo('obstacle in the right is at ')
    # rospy.loginfo(sensor_laser.ranges[0])

def callback_odom(sensor_odom):
    # rospy.loginfo('current orientation is ')
    # rospy.loginfo([sensor_odom.pose.pose.orientation.x, 
    # sensor_odom.pose.pose.orientation.y, 
    # sensor_odom.pose.pose.orientation.z, sensor_odom.pose.pose.orientation.w])
    # rospy.loginfo(sensor_odom.pose.pose.orientation.y)
    # rospy.loginfo(sensor_odom.pose.pose.orientation.z)
    # rospy.loginfo(sensor_odom.pose.pose.orientation.w)
    (roll, pitch, yaw) = euler_from_quaternion([sensor_odom.pose.pose.orientation.x, 
    sensor_odom.pose.pose.orientation.y, sensor_odom.pose.pose.orientation.z, 
    sensor_odom.pose.pose.orientation.w])
    # rospy.loginfo(f"the values of angles are {roll}, {pitch}, {yaw}")
    angle_r.data = yaw
    pose_x.data = sensor_odom.pose.pose.position.x
    rospy.loginfo(f"position x:= {pose_x.data}")

def turtlebot_nav():
    rospy.init_node('turtle_nav', anonymous=True)
    rospy.loginfo('turtle_nav node has started')
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rospy.Subscriber('/kobuki/laser/scan', LaserScan, callback_laser)
    rospy.Subscriber('/odom', Odometry, callback_odom)
    # rospy.spin()
    rate = 10       # the rate at which control loop publishes
    r = rospy.Rate(rate)
    error_last = 0.0
    error_pose_last = 0.0
    input_velocity = Twist(linear = Vector3(0.0,0.0,0.0), 
    angular = Vector3(0.0,0.0,0.0))
    angle_d = 0*(math.pi) # drift might occur at +pi and -pi value because of sudden transition in yaw reading
    pose_xd = Float32(data = 0.0)
    kp_x = 1.5
    ki_x = 0.01
    kp = 1.75
    ki = 0.01
    error_sum = 0.0
    error_pose_sum = 0.0
    while not rospy.is_shutdown():
        error = angle_d - angle_r.data
        error_pose = pose_xd.data - pose_x.data
        while (error > math.pi):
            error -= 2*math.pi
        while (error < -math.pi):
            error += 2*math.pi
        error_sum = error + error_last
        input_cmd = kp*error + ki*error_sum
        rospy.loginfo(f"angle: {angle_r.data}")
        # if input_cmd >= 1.8:
        #     input_cmd = 1.8
        # if input_cmd <= -1.8:
        #     input_cmd = -1.8
        # rospy.loginfo(f"input_velocity is: {input_cmd}")
        error_pose_sum = error_pose + error_pose_last
        velocity_x = kp_x*error_pose + ki_x*error_pose_sum
        input_velocity.linear = Vector3(velocity_x,0.0,0.0)
        input_velocity.angular = Vector3(0.0,0.0,input_cmd)
        pub.publish(input_velocity)
        error_last = error_sum
        error_pose_last = error_pose_sum
        r.sleep()
if __name__ == '__main__':
    try:
        turtlebot_nav()
    except rospy.ROSInterruptException:
        pass