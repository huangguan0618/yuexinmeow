#include "gif_frames.h"
#include "lcd/lcd.h"

#define FRAME_X ((LCD_W - GIF_FRAME_W) / 2)
#define FRAME_Y ((LCD_H - GIF_FRAME_H) / 2)
#define FRAME_DELAY 80

static void io_init(void) {
  Lcd_Init();
  LCD_Clear(BLACK);
}

static void draw_frame(int frame) {
  int i;

  LCD_Address_Set(FRAME_X, FRAME_Y, FRAME_X + GIF_FRAME_W - 1,
                  FRAME_Y + GIF_FRAME_H - 1);
  for (i = 0; i < GIF_FRAME_W * GIF_FRAME_H; i++) {
    LCD_WR_DATA(gif_frames[frame][i]);
  }
}

int main(void) {
  int frame = 0;

  io_init();

  while (1) {
    draw_frame(frame);
    delay_1ms(FRAME_DELAY);

    frame++;
    if (frame >= GIF_FRAME_COUNT) {
      frame = 0;
    }
  }
}
