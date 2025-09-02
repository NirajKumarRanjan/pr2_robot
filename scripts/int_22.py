#!usr/bin/env python
import rospy
from std_msgs.msg import Int32
import math

def callback(val_2):
    rospy.loginfo('the received value is')
    # rospy.loginfo(val_2.data ** 2)
    rospy.loginfo(math.cos(math.pi/val_2.data))

def fun_2():
    rospy.init_node('int_22', anonymous=True)
    rospy.Subscriber('msg_1', Int32, callback)
    pub = rospy.Publisher('msg_2', Int32, queue_size=10)
    rate = 10
    r = rospy.Rate(rate)
    while not rospy.is_shutdown():
        rospy.loginfo('enter any integer value')
        value_send = input()
        value_send = int(value_send)
        rospy.loginfo(value_send)
        pub.publish(value_send)
        r.sleep()

if __name__ == '__main__':
    try:
        fun_2()
    except rospy.ROSInterruptException:
        pass