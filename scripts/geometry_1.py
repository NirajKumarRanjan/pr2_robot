#!usr/bin/env python
import rospy
from geometry_msgs.msg import Twist

def send_twist():
    rospy.init_node('turtlebot_control', anonymous=True)
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rate = 20
    r = rospy.Rate(20)
    twist_msg = Twist()
    twist_msg.linear.x = 0.03
    twist_msg.linear.y = 0.0
    twist_msg.linear.z = 0.0
    twist_msg.angular.x = 0.0
    twist_msg.angular.y = 0.0
    twist_msg.angular.z = 0.5
    while not rospy.is_shutdown():
        pub.publish(twist_msg)
        r.sleep()

if __name__ =='__main__':
    try:
        send_twist()
    except rospy.ROSInterruptException:
        pass