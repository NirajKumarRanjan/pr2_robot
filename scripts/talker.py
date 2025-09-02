#!/usr/bin/env python
import rospy
from std_msgs.msg import String

def talker():
    rospy.init_node('talker_node', anonymous=True)
    my_pub = rospy.Publisher('chatter', String, queue_size=10)
    #my_str = "hello world"
    
    r = rospy.Rate(10)
    while not rospy.is_shutdown():
        #hello_str = "%s" % my_str, rospy.get_time()
        hello_str = "hi there %s" % rospy.get_time()
        #print(hello_str)
        my_pub.publish(hello_str)
        r.sleep()


if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass