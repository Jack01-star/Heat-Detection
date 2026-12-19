import sys
import cv2
import numpy as np
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QApplication

class HeavyThermalAnalyticsEngine(QThread):
    # Signal to transmit heavily processed array back to rendering
    frame_processed = pyqtSignal(object)

    def __init__(self):
        super().__init__()
        self.active = True

    def run(self):
        cap = cv2.VideoCapture(0)
        
        while self.active:
            ret, frame = cap.read()
            if not ret:
                break
                
            # === HEAVY VIDEO ANALYTICS & THERMAL MAPPING ===
            # 1. Flip horizontally for natural mirror feel
            flipped = cv2.flip(frame, 1)
            
            # 2. Convert to Grayscale to calculate intensity profiles
            gray = cv2.cvtColor(flipped, cv2.COLOR_BGR2GRAY)
            
            # 3. Heavy Compute: Apply False-Color Jet Map (Simulating thermal AI cameras)
            # This applies a mathematical colormap across single-channel intensity pixels
            thermal_map = cv2.applyColorMap(gray, cv2.COLORMAP_JET)
            
            # 4. Calculate overall motion/light intensity to simulate threat/activity scoring
            mean_intensity = np.mean(gray)
            threat_level = int((mean_intensity / 255.0) * 100)
            
            # 5. Draw interactive analytics overlays & dynamic activity bar
            cv2.putText(thermal_map, f"ACTIVITY THREAT LEVEL: {threat_level}%", (15, 35), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
            
            # Color coding the indicator based on pixel activity
            bar_color = (0, 0, 255) if threat_level > 40 else (0, 255, 0)
            
            # Draw a dynamic threshold alert bar at the bottom
            cv2.rectangle(thermal_map, (15, 50), (15 + threat_level * 3, 70), bar_color, -1)
            cv2.putText(thermal_map, "THERMAL-SENSE ENGAGED", (15, 95), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1, cv2.LINE_AA)
            # ===============================================
            
            # Emit the full-color transformed frame instantly to UI
            self.frame_processed.emit(thermal_map)
            self.msleep(30) # ~33 FPS ceiling
            
        cap.release()

    def stop(self):
        self.active = True
        self.wait()

def render_thermal_stream(frame):
    # Display the high-octane analytics stream in an OpenCV popup window
    cv2.imshow("Camster AI - Thermal Analytics Suite", frame)
    
    # Press 'q' to safely terminate execution
    if cv2.waitKey(1) & 0xFF == ord('q'):
        engine_thread.stop()
        cv2.destroyAllWindows()
        sys.exit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    engine_thread = HeavyThermalAnalyticsEngine()
    engine_thread.frame_processed.connect(render_thermal_stream)
    engine_thread.start()
    
    sys.exit(app.exec_())

