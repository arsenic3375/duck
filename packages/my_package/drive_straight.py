#!/usr/bin/env python3
import rospy
from duckietown_msgs.msg import Twist2DStamped

rospy.init_node('drive_straight_node')

vehicle = rospy.get_param('~veh', 'alphaduck')
pub = rospy.Publisher(f'/{vehicle}/car_cmd_switch_node/cmd', Twist2DStamped, queue_size=1)

rospy.sleep(1.0)  # wait for publisher to register

msg = Twist2DStamped()
msg.v = 0.3   # forward speed (m/s)
msg.omega = 0.0  # no rotation

rospy.loginfo("Driving straight...")
start = rospy.Time.now()

rate = rospy.Rate(10)
while (rospy.Time.now() - start).to_sec() < 10.0:
    msg.header.stamp = rospy.Time.now()
    pub.publish(msg)
    rate.sleep()

# Stop
msg.v = 0.0
msg.omega = 0.0
msg.header.stamp = rospy.Time.now()
pub.publish(msg)
rospy.loginfo("Stopped.")