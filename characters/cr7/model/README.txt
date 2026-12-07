3D MODEL of this streamer  (model/look.json)
================================================
The game draws every streamer with its own built-in 3D runner body. Edit look.json to change how this streamer looks:

  skin / hair / top / pants / shoe   colours (#rrggbb)   skin, hair, jacket or shirt, trousers, sneakers
  hairStyle    "bun" | "short" | "long" | "cap"          (cap uses capColor)
  capColor     "#rrggbb"                                   colour of the cap when hairStyle is "cap"
  outfit       "jacket" (collar + long sleeves) | "tee"    (tee = short sleeves, bare forearms)
  scale        0.9 .. 1.1                                   body size (1.0 = normal)

The FACE comes from the photos in ../images/  (head.png is glued onto the 3D head).
After editing, run build.py / build.bat.
(Importing a fully custom rigged model, e.g. .glb with run/jump/slide animations, is not built in yet.)
