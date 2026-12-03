import rclpy
from rclpy.node import Node
from person_msgs.srv import Query   #変更: 作ったQuery型を使う

rclpy.init()
node = Node("listener")

class Listener(Node):
    def __init__(self):
        super().__init__("listener")
        self.sub = self.crate_subscription(Iny16,"countup",self.cb,10)
    def cd(self,msg):
        self.get_logger().info("Listen: %d" % msg.data)

def main():
    rclpy.init()
    node = Listener
    rclpy.spin(node)
