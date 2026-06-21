import os

file_path = "app.py"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Encontrar el inicio de RAINBOW_ACCENTS y el final de render_reveal
start_idx = -1
end_idx = -1

for i, line in enumerate(lines):
    if "RAINBOW_ACCENTS =" in line:
        start_idx = i
    if line.strip() == "def main():":
        end_idx = i
        break

if start_idx != -1 and end_idx != -1:
    new_code = """def build_timeline_html() -> str:
    items = []
    for i, ev in enumerate(TIMELINE):
        is_last = (i == len(TIMELINE) - 1)
        
        img_html = ""
        if ev.get("imagen"):
            b64 = img_to_b64(ev["imagen"])
            if b64:
                img_html = f'''
                <div style="margin:16px auto;max-width:300px;">
                  <img src="{b64}" style="width:100%;aspect-ratio:1;object-fit:cover;
                    border-radius:12px;display:block;margin:0 auto;
                    box-shadow:0 8px 24px rgba(0,0,0,0.3);">
                </div>'''

        items.append(f'''
        <div class="bday-timeline-item" id="item-{i}">
          <div class="bday-timeline-dot {'dot-last' if is_last else ''}"></div>
          <div class="bday-timeline-card">
            <div class="bday-timeline-date">{ev['fecha']}</div>
            <div class="bday-timeline-title">{ev['titulo']}</div>
            {img_html}
            <div class="bday-timeline-text">{ev['texto']}</div>
          </div>
        </div>
        ''')
    return "".join(items)


def render_reveal():
    timeline_html = build_timeline_html()

    st.markdown('''
    <style>
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"], .stApp, body {
        background: #0d1b2a !important;
        overflow-x: hidden !important;
    }
    .block-container { padding: 0 !important; max-width: 100vw !important; }
    [data-testid="stHeader"],[data-testid="stToolbar"],
    [data-testid="stDecoration"],footer { display: none !important; }
    </style>
    ''', unsafe_allow_html=True)

    overlay = f'''
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600&family=Karla:wght@400;500&display=swap');

#bday-root {{
  position: absolute;
  top: 0; left: 0;
  width: 100vw; 
  min-height: 100vh;
  z-index: 99999;
  background: #0d1b2a;
  font-family: 'Karla', sans-serif;
  color: #f1ede4;
}}

.bday-content {{
  position: relative;
  z-index: 2;
  width: 100%;
  padding-bottom: 80px;
}}

.bday-hero {{
  width: 100%;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 60px 40px;
  box-sizing: border-box;
  position: relative;
}}
.bday-h1 {{
  font-family: 'Fraunces', serif;
  font-size: clamp(3.5rem, 8vw, 7rem);
  font-weight: 500;
  line-height: 1.1;
  margin: 0 0 24px;
  color: #ff8fa3;
}}
.bday-sub {{
  font-family: 'Karla', sans-serif;
  font-size: clamp(1.1rem, 2.2vw, 1.4rem);
  color: #f1ede4;
  letter-spacing: 1px;
  font-weight: 400;
  opacity: 0.9;
}}
.bday-scroll-hint {{
  position: absolute;
  bottom: 40px;
  font-size: 1.5rem;
  color: #7fd8e8;
  animation: float 2s ease-in-out infinite;
  opacity: 0.7;
}}

@keyframes float {{
  0%,100% {{ transform: translateY(0); }}
  50%      {{ transform: translateY(-10px); }}
}}

.bday-timeline-section {{
  max-width: 800px;
  margin: 0 auto;
  padding: 80px 24px;
  position: relative;
}}
.bday-section-title {{
  font-family: 'Fraunces', serif;
  font-size: clamp(2rem, 4vw, 3rem);
  font-weight: 500;
  text-align: center;
  margin-bottom: 80px;
  color: #ff8fa3;
}}

.timeline-container {{
  position: relative;
  padding-left: 30px;
}}

.timeline-track-static {{
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 2px;
  background: rgba(127, 216, 232, 0.1);
  border-radius: 2px;
}}

.timeline-track-fill {{
  position: absolute;
  left: 0;
  top: 0;
  width: 2px;
  background: #7fd8e8;
  height: 0%; 
  border-radius: 2px;
  box-shadow: 0 0 8px rgba(127, 216, 232, 0.4);
}}

.timeline-comet {{
  position: absolute;
  left: -3px;
  top: 0;
  width: 8px;
  height: 8px;
  background: #f4c95d;
  border-radius: 50%;
  box-shadow: 0 0 15px 4px rgba(244, 201, 93, 0.6), 0 0 30px 8px rgba(127, 216, 232, 0.3);
  transform: translateY(-50%);
  z-index: 10;
}}

.timeline-flash {{
  position: absolute;
  left: -20px;
  width: 40px;
  height: 40px;
  background: radial-gradient(circle, rgba(244,201,93,0.8) 0%, rgba(244,201,93,0) 70%);
  border-radius: 50%;
  pointer-events: none;
  opacity: 0;
  z-index: 5;
  mix-blend-mode: screen;
}}

.bday-timeline-item {{
  position: relative;
  margin-bottom: 60px;
}}
.bday-timeline-dot {{
  position: absolute;
  left: -34px;
  top: 24px;
  width: 10px;
  height: 10px;
  background: #16324a;
  border: 2px solid rgba(127, 216, 232, 0.3);
  border-radius: 50%;
  z-index: 2;
  transition: all 0.3s ease;
}}
.dot-last {{
  border-color: #ff8fa3;
}}

.bday-timeline-item.active .bday-timeline-dot {{
  background: #f4c95d;
  border-color: #f4c95d;
  box-shadow: 0 0 12px rgba(244, 201, 93, 0.5);
}}

.bday-timeline-card {{
  background: rgba(22, 50, 74, 0.45);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(127, 216, 232, 0.15);
  border-radius: 16px;
  padding: clamp(20px, 4vw, 32px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.2);
}}

.bday-timeline-date {{
  font-family: 'Karla', sans-serif;
  font-size: 0.85rem;
  color: #7fd8e8;
  letter-spacing: 2px;
  text-transform: uppercase;
  margin-bottom: 8px;
  font-weight: 500;
}}
.bday-timeline-title {{
  font-family: 'Fraunces', serif;
  font-size: clamp(1.4rem, 2.5vw, 1.8rem);
  font-weight: 500;
  color: #ff8fa3;
  margin-bottom: 12px;
  line-height: 1.2;
}}
.bday-timeline-text {{
  font-family: 'Karla', sans-serif;
  font-size: clamp(1rem, 1.5vw, 1.1rem);
  color: #f1ede4;
  line-height: 1.7;
  opacity: 0.95;
  white-space: pre-line;
}}

.bday-closing {{
  text-align: center;
  padding: 80px 24px;
  max-width: 600px;
  margin: 0 auto;
}}
.bday-closing-text {{
  font-family: 'Fraunces', serif;
  font-size: clamp(1.4rem, 3vw, 1.8rem);
  color: #f1ede4;
  line-height: 1.6;
  font-weight: 500;
  margin-bottom: 30px;
}}
.bday-firma {{
  display: block;
  font-size: clamp(1.2rem, 2.5vw, 1.4rem);
  font-family: 'Karla', sans-serif;
  color: #7fd8e8;
  letter-spacing: 1px;
}}

.bday-btn {{
  display: block;
  margin: 0 auto;
  padding: 14px 40px;
  background: rgba(22, 50, 74, 0.8);
  border: 1px solid rgba(127, 216, 232, 0.3);
  border-radius: 50px;
  color: #f1ede4;
  font-family: 'Karla', sans-serif;
  font-size: 1.1rem;
  font-weight: 500;
  cursor: pointer;
  letter-spacing: 0.5px;
  transition: all 0.3s ease;
  backdrop-filter: blur(8px);
}}
.bday-btn:hover {{
  background: rgba(127, 216, 232, 0.15);
  border-color: rgba(127, 216, 232, 0.6);
  transform: translateY(-2px);
}}
.bday-tip {{
  display: none;
  margin: 16px auto 0;
  max-width: 350px;
  padding: 14px 20px;
  background: rgba(22, 50, 74, 0.6);
  border: 1px solid rgba(255, 143, 163, 0.3);
  border-radius: 12px;
  font-size: 0.95rem;
  color: #f1ede4;
  text-align: center;
  line-height: 1.5;
}}
</style>

<div id="bday-root">
  <div class="bday-content">

    <div class="bday-hero">
      <h1 class="bday-h1">Feliz cumpleaños,<br>mi niñita</h1>
      <p class="bday-sub">{APODOS_BANNER}</p>
      <div class="bday-scroll-hint">↓</div>
    </div>

    <div class="bday-timeline-section" id="timeline-sec">
      <div class="bday-section-title">Nuestra historia</div>
      
      <div class="timeline-container" id="timeline-container">
        <div class="timeline-track-static" id="track-static"></div>
        <div class="timeline-track-fill" id="track-fill"></div>
        <div class="timeline-comet" id="comet"></div>
        
        {timeline_html}
      </div>
    </div>

    <div class="bday-closing">
      <p class="bday-closing-text">
        Hoy cumples un año más,<br>
        y yo sigo siendo el mismo tóxico de siempre,<br>
        pero tuyo uwu
      </p>
      <span class="bday-firma">Feliz cumpleaños, mi niñita.</span>
    </div>

    <div style="text-align:center;padding-bottom:70px;">
      <button class="bday-btn" onclick="bdayToggleTip()">Guardar recuerdo</button>
      <div class="bday-tip" id="bday-tip-box">
        Tómale una captura de pantalla —<br>quedará perfecta en tu galería uwu
      </div>
    </div>

  </div>
</div>

<script>
(function() {{
  var trackFill   = document.getElementById('track-fill');
  var comet       = document.getElementById('comet');
  var timelineContainer = document.getElementById('timeline-container');
  var items = document.querySelectorAll('.bday-timeline-item');
  var dots  = document.querySelectorAll('.bday-timeline-dot');
  var flashes = [];

  dots.forEach(function(dot) {{
     var flash = document.createElement('div');
     flash.className = 'timeline-flash';
     timelineContainer.appendChild(flash);
     flashes.push({{ el: flash, triggered: false, topOffset: 0 }});
  }});

  function updateTimeline() {{
    if (!timelineContainer) return;
    
    var containerRect = timelineContainer.getBoundingClientRect();
    var viewportHeight = window.innerHeight;
    
    var totalHeight = timelineContainer.offsetHeight;
    var startOffset = viewportHeight * 0.5;
    var distanceScrolled = startOffset - containerRect.top;
    
    var progressPx = Math.max(0, distanceScrolled);
    progressPx = Math.min(progressPx, totalHeight);
    var progressPct = (progressPx / totalHeight) * 100;
    
    trackFill.style.height = progressPct + '%';
    comet.style.top = progressPct + '%';
    
    items.forEach(function(item, i) {{
       var dotRect = dots[i].getBoundingClientRect();
       var dotTopRel = dotRect.top - containerRect.top + (dotRect.height / 2);
       
       flashes[i].topOffset = dotTopRel;
       flashes[i].el.style.top = (dotTopRel - 20) + 'px';
       
       if (progressPx >= dotTopRel) {{
          item.classList.add('active');
          if (!flashes[i].triggered) {{
             flashes[i].triggered = true;
             var f = flashes[i].el;
             f.style.transition = 'none';
             f.style.opacity = '1';
             f.style.transform = 'scale(0.5)';
             
             void f.offsetWidth;
             
             f.style.transition = 'all 0.6s cubic-bezier(0.1, 0.8, 0.3, 1)';
             f.style.opacity = '0';
             f.style.transform = 'scale(2.5)';
          }}
       }} else {{
          item.classList.remove('active');
          flashes[i].triggered = false;
       }}
    }});
  }}

  window.addEventListener('scroll', updateTimeline);
  window.addEventListener('resize', updateTimeline);
  setTimeout(updateTimeline, 100);

  window.bdayToggleTip = function() {{
    window.print();
    var t = document.getElementById('bday-tip-box');
    t.style.display = 'block';
  }};
}})();
</script>
'''

    overlay_clean = "\\n".join(line.strip() for line in overlay.split("\\n"))
    st.markdown(overlay_clean, unsafe_allow_html=True)

"""
    
    new_lines = lines[:start_idx] + [new_code + "\n"] + lines[end_idx:]
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("app.py updated successfully.")
else:
    print("Could not find start or end markers.")
