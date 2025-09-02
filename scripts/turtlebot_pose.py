#!usr/bin/env python
import rospy
from geometry_msgs.msg import Pose
from nav_msgs.msg import Odometry

def callback(odom_msg):
    rospy.loginfo(odom_msg.pose.pose.position.x)



def read_pose():
    rospy.init_node('turtlebot_pose', anonymous=True)
    rospy.Subscriber('/odom', Odometry, callback)

    rospy.spin()




if __name__ == '__main__':
    try:
        read_pose()
    except rospy.ROSInterruptException:
        pass