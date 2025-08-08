# scripts/teleop_node.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from rclpy.duration import Duration

# Pemetaan Tombol & Sumbu PS4 Controller di Linux
# Mungkin perlu disesuaikan
AXIS_LEFT_STICK_X = 0
AXIS_LEFT_STICK_Y = 1
AXIS_RIGHT_STICK_X = 3
AXIS_RIGHT_STICK_Y = 4
AXIS_DPAD_X = 6
AXIS_DPAD_Y = 7
BTN_L1 = 4
BTN_R1 = 5
BTN_L2_AXIS = 2
BTN_R2_AXIS = 5


class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_node')

        # Publishers
        self.base_pub = self.create_publisher(Twist, '/diff_drive_controller/cmd_vel_unstamped', 10)
        self.arm_pub = self.create_publisher(JointTrajectory, '/joint_trajectory_controller/joint_trajectory', 10)

        # Subscriber
        self.joy_sub = self.create_subscription(Joy, 'joy', self.joy_callback, 10)

        # Nama sendi sesuai urutan di URDF/YAML
        self.arm_joint_names = [f'arm_joint_{i+1}' for i in range(6)]
        self.joint_positions = [0.0] * 6
        
        # Faktor kecepatan
        self.base_speed_factor = 0.5
        self.arm_speed_factor = 0.05
        
        self.get_logger().info("Teleop Node Siap. Kendalikan base dengan stik kiri, dan arm dengan tombol lainnya.")

    def joy_callback(self, msg: Joy):
        # --- Kontrol Base ---
        base_twist = Twist()
        base_twist.linear.x = msg.axes[AXIS_LEFT_STICK_Y] * self.base_speed_factor
        base_twist.angular.z = msg.axes[AXIS_LEFT_STICK_X] * self.base_speed_factor
        self.base_pub.publish(base_twist)

        # --- Kontrol Arm ---
        # Gunakan DPAD untuk Joint 1 (kiri/kanan) dan 2 (atas/bawah)
        self.joint_positions[0] += msg.axes[AXIS_DPAD_X] * self.arm_speed_factor
        self.joint_positions[1] -= msg.axes[AXIS_DPAD_Y] * self.arm_speed_factor

        # Gunakan Stik Kanan untuk Joint 3 dan 4
        self.joint_positions[2] -= msg.axes[AXIS_RIGHT_STICK_Y] * self.arm_speed_factor
        self.joint_positions[3] += msg.axes[AXIS_RIGHT_STICK_X] * self.arm_speed_factor
        
        # Gunakan L1/R1 untuk Joint 5
        if msg.buttons[BTN_L1]:
            self.joint_positions[4] -= self.arm_speed_factor
        if msg.buttons[BTN_R1]:
            self.joint_positions[4] += self.arm_speed_factor
            
        # Gunakan L2/R2 untuk Joint 6 (axes, bukan tombol biasa)
        # Nilai axis L2/R2 dari -1 (dilepas) hingga 1 (ditekan penuh)
        self.joint_positions[5] += ((msg.axes[BTN_R2_AXIS] - msg.axes[BTN_L2_AXIS]) / 2) * self.arm_speed_factor

        # Batasi posisi sendi
        for i in range(6):
            self.joint_positions[i] = max(-1.57, min(1.57, self.joint_positions[i]))

        # Buat dan publikasikan pesan JointTrajectory
        traj_msg = JointTrajectory()
        traj_msg.header.stamp = self.get_clock().now().to_msg()
        traj_msg.joint_names = self.arm_joint_names
        
        point = JointTrajectoryPoint()
        point.positions = self.joint_positions
        point.time_from_start = Duration(seconds=0.1).to_msg()
        
        traj_msg.points.append(point)
        self.arm_pub.publish(traj_msg)

def main(args=None):
    rclpy.init(args=args)
    node = TeleopNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()