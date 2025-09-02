#!usr/bin/env python
import rospy
from std_msgs.msg import String

def callback(msg_1):
    rospy.loginfo(msg_1.data)

def communication_2():
    rospy.Subscriber('chat_1', String, callback)
    pub = rospy.Publisher('chat_2', String, queue_size=10)
    rospy.init_node('user_2', anonymous=True)
    rate = 10
    r = rospy.Rate(rate)
    while not rospy.is_shutdown():
        user_input = input()
        rospy.loginfo(user_input)
        pub.publish(user_input)

if __name__ == '__main__':
    try:
        communication_2()
    except rospy.ROSInterruptException:
        pass