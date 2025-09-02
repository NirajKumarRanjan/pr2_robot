#!/usr/bin/env python
import rospy
from std_msgs.msg import String

def callback(msg):
    rospy.loginfo(msg.data)

def subscriber():
    rospy.init_node('my_listener', anonymous=True)
    rospy.Subscriber('/chatter', String, callback)
    rospy.spin()


if __name__ == '__main__':
    try:
        subscriber()
    except rospy.ROSInterruptException:
        pass