

# Simulasi Mobile Manipulator dengan ROS 2 Jazzy

Proyek ini berisi simulasi robot manipulator bergerak (*mobile manipulator*) yang dibangun menggunakan ROS 2 Jazzy, URDF, Gazebo, dan `ros2_control`. Robot ini terdiri dari dasar beroda empat (*4-wheel base*) dan lengan robotik 6-DOF yang terpasang di atasnya. Seluruh sistem dapat dikendalikan secara *real-time* menggunakan controller Sony PlayStation 4 (PS4).

-----

## Fitur 🌟

  - **Model Robot**: Robot manipulator bergerak yang terdiri dari dasar beroda empat dan lengan 6-DOF.
  - **Simulasi Fisika**: Dibangun di atas Gazebo untuk simulasi fisika yang akurat.
  - **Kontrol Lanjutan**: Menggunakan `ros2_control` untuk kontrol sendi yang andal dan standar industri.
  - **Teleoperasi Intuitif**: Kendali penuh menggunakan controller PS4 untuk menggerakkan dasar dan lengan secara bersamaan.
  - **Modular**: Struktur file menggunakan XACRO yang memungkinkan modifikasi dan ekspansi model dengan mudah.

-----

##  Persyaratan Sistem 🛠️

  - **OS**: Ubuntu 24.04
  - **ROS Version**: ROS 2 Jazzy Jalisco
  - **Dependensi Lain**:
      - `joy`
      - `gazebo_ros_pkgs`
      - `ros2_control`
      - `ros2_controllers`
      - `xacro`

Anda dapat menginstal semua dependensi yang diperlukan dengan perintah berikut:

```bash
sudo apt update && sudo apt install ros-jazzy-joy ros-jazzy-gazebo-ros-pkgs ros-jazzy-ros2-control ros-jazzy-ros2-controllers ros-jazzy-xacro
```

-----

##  Instalasi dan Build ⚙️

1.  **Kloning (atau Buat) Paket**:
    Pastikan paket `my_mobile_manipulator` ini berada di dalam direktori `src` dari workspace ROS 2 Anda (`~/ros2_ws/src/`).

2.  **Build Workspace**:
    Navigasi ke direktori utama workspace Anda dan jalankan `colcon build`.

    ```bash
    cd ~/ros2_ws
    colcon build --packages-select my_mobile_manipulator
    ```

3.  **Source Workspace**:
    Setiap kali Anda membuka terminal baru, jangan lupa untuk men-`source` workspace Anda.

    ```bash
    source ~/ros2_ws/install/setup.bash
    ```

-----

## Menjalankan Simulasi 🚀

Untuk menjalankan simulasi lengkap (Gazebo, RViz, dan semua node yang diperlukan), pastikan controller PS4 Anda terhubung ke komputer, lalu jalankan perintah berikut:

```bash
ros2 launch my_mobile_manipulator start_simulation.launch.py
```

Dua jendela utama akan muncul: **Gazebo**, yang menampilkan simulasi fisika robot, dan **RViz**, untuk visualisasi data sensor dan status robot.

-----

## Skema Kontrol PS4 🎮

Kendali robot dirancang agar intuitif, memisahkan pergerakan dasar dan lengan.

| Komponen Robot | Aksi | Tombol Controller PS4 |
| :--- | :--- | :--- |
| **Dasar Bergerak** | Maju / Mundur | **Stik Kiri** (Atas/Bawah) |
| | Berbelok Kiri / Kanan | **Stik Kiri** (Kiri/Kanan) |
| **Lengan (Arm)** | Sendi 1 (Base Rotate) | **D-Pad** (Kiri/Kanan) |
| | Sendi 2 (Shoulder) | **D-Pad** (Atas/Bawah) |
| | Sendi 3 (Elbow) | **Stik Kanan** (Atas/Bawah) |
| | Sendi 4 (Wrist Pitch) | **Stik Kanan** (Kiri/Kanan) |
| | Sendi 5 (Wrist Roll) | **L1** (Kurangi) / **R1** (Tambah) |
| | Sendi 6 (Gripper Roll) | **L2** (Kurangi) / **R2** (Tambah) |

-----

##  Struktur Proyek 📂

  - **/urdf/**: Berisi file-file XACRO yang mendefinisikan model robot (`base.urdf.xacro`, `arm.urdf.xacro`, dan file utama `mobile_manipulator.urdf.xacro`).
  - **/launch/**: Berisi file launch utama (`start_simulation.launch.py`) untuk menjalankan semua node yang diperlukan.
  - **/config/**: Berisi file konfigurasi (`controllers.yaml`) untuk `ros2_control` yang mendefinisikan controller untuk dasar dan lengan.
  - **/scripts/**: Berisi node Python kustom (`teleop_node.py`) yang menerjemahkan input controller menjadi perintah untuk robot.