#!usr/bin/env python
import rospy
from std_msgs.msg import String

def callback(msg_2):
    rospy.loginfo(msg_2.data)

def communication_1():
    rospy.Subscriber('chat_2', String, callback)
    pub = rospy.Publisher('chat_1', String, queue_size=10)
    rospy.init_node('user_1', anonymous=True)
    rate= 10
    r = rospy.Rate(rate)
    while not rospy.is_shutdown():
        user_input = input()
        rospy.loginfo(user_input)
        pub.publish(user_input)
        r.sleep()

if __name__ == '__main__':
    try:
        communication_1()

    except rospy.ROSInterruptException:
        pass
            
