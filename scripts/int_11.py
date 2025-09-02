#!usr/bin/env python
import rospy
from std_msgs.msg import Int32
import math

def callback(val_1):
    rospy.loginfo('the received value is ')
    # rospy.loginfo(val_1.data ** 2)
    rospy.loginfo(math.sin(math.pi/val_1.data))

def fun_1():
    rospy.Subscriber('msg_2', Int32, callback)
    pub = rospy.Publisher('msg_1', Int32, queue_size=10)
    rospy.init_node('int_11', anonymous=True)
    rate = 10
    r = rospy.Rate(rate)
    while not rospy.is_shutdown():
        rospy.loginfo('enter any integer value ')
        value_send = input()
        value_send = int(value_send)
        rospy.loginfo(value_send)
        pub.publish(value_send)
        r.sleep()

if __name__ == '__main__':
    try:
        fun_1()
    except rospy.ROSInterruptException:
        pass