#include "main.h"
#include "platform.h"

#include <limits.h>

extern I2C_HandleTypeDef hi2c1;

#define VL53L8CX_I2C_TIMEOUT_MS 5000U

uint8_t VL53L8CX_RdByte(VL53L8CX_Platform *p_platform,
                        uint16_t RegisterAdress,
                        uint8_t *p_value)
{
  return VL53L8CX_RdMulti(p_platform, RegisterAdress, p_value, 1U);
}

uint8_t VL53L8CX_WrByte(VL53L8CX_Platform *p_platform,
                        uint16_t RegisterAdress,
                        uint8_t value)
{
  return VL53L8CX_WrMulti(p_platform, RegisterAdress, &value, 1U);
}

uint8_t VL53L8CX_WrMulti(VL53L8CX_Platform *p_platform,
                         uint16_t RegisterAdress,
                         uint8_t *p_values,
                         uint32_t size)
{
  if (size > UINT16_MAX)
  {
    return 1U;
  }

  return (uint8_t)HAL_I2C_Mem_Write(&hi2c1, p_platform->address,
                                    RegisterAdress, I2C_MEMADD_SIZE_16BIT,
                                    p_values, (uint16_t)size,
                                    VL53L8CX_I2C_TIMEOUT_MS);
}

uint8_t VL53L8CX_RdMulti(VL53L8CX_Platform *p_platform,
                         uint16_t RegisterAdress,
                         uint8_t *p_values,
                         uint32_t size)
{
  if (size > UINT16_MAX)
  {
    return 1U;
  }

  return (uint8_t)HAL_I2C_Mem_Read(&hi2c1, p_platform->address,
                                   RegisterAdress, I2C_MEMADD_SIZE_16BIT,
                                   p_values, (uint16_t)size,
                                   VL53L8CX_I2C_TIMEOUT_MS);
}

uint8_t VL53L8CX_WaitMs(VL53L8CX_Platform *p_platform, uint32_t TimeMs)
{
  (void)p_platform;
  HAL_Delay(TimeMs);
  return 0U;
}

void VL53L8CX_SwapBuffer(uint8_t *buffer, uint16_t size)
{
  uint32_t index;

  for (index = 0U; index + 3U < size; index += 4U)
  {
    uint8_t temporary = buffer[index];
    buffer[index] = buffer[index + 3U];
    buffer[index + 3U] = temporary;

    temporary = buffer[index + 1U];
    buffer[index + 1U] = buffer[index + 2U];
    buffer[index + 2U] = temporary;
  }
}
