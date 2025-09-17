import sys
import esptool
import os
from gui.main_ui import Ui_MainWindow
from serial.tools import list_ports
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QFileDialog
)



class Flash_app(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.firmware_file = None

        ports_list = list_ports.comports()
        ports = [port.device for port in ports_list]
        self.ui.port_selector.addItems(ports)
        self.ui.port_selector.setCurrentText(ports[0])
        
        self.ui.port_selector.currentTextChanged.connect(self.update_current_port)

        self.ui.firmware_selector.clicked.connect(self.firmware_selector)
        self.ui.erase_button.clicked.connect(self.erase_flash)
        self.ui.flash_button.clicked.connect(self.write_firmware)
        self.current_port = ports[0]

    def update_current_port(self, port):
        self.current_port = port
        print(port)

    def firmware_selector(self):
        """
        Abre el diálogo de selección de archivos para el firmware.
        """
        # Usamos QFileDialog.getOpenFileName para seleccionar el archivo .bin
        firmware_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Firmware para ESP32",
            "",
            "Archivos de Firmware (*.bin);;Todos los archivos (*)"
        )
        
        if firmware_path:
            # Si se selecciona un archivo, actualiza el QLineEdit o QLabel
            self.ui.firmware_label.setText(firmware_path)
            # Aquí podrías guardar la ruta en una variable de clase si la necesitas después
            self.firmware_file = firmware_path
    
    def write_firmware(self):
        if  not self.current_port:
            print("port not selected")
            return
        if self.firmware_file:
            if not os.path.exists(self.firmware_file):
                print(f"Error: El archivo de firmware no se encuentra en la ruta: {self.firmware_file}")
                return
            else:
                args = [
                    "--port", self.current_port,
                    "--baud", "460800",
                    "write_flash", "0x1000",
                    self.firmware_file
                ]
                try:
                    esptool.main(args)
                except Exception as err:
                    print(f"Flash error: {err}")
        else:
            print("Firmware not selected")
            return

    def erase_flash(self):
        if  not self.current_port:
            print("port not selected")
        else:
            print(f"Iniciando el borrado de la memoria flash en {self.current_port}...")
            args = ["--port", self.current_port, "erase_flash"]
            try:
                esptool.main(args)
                print("\n¡Borrado de la memoria flash completado con éxito! ✅")
            except Exception as err:
                print(f"Error: {err}")
                
            


    



if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = Flash_app()
    window.show()
    sys.exit(app.exec())