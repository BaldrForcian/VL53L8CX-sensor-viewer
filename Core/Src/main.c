/* USER CODE BEGIN Header */
/**
  ******************************************************************************
  * @file           : main.c
  * @brief          : Main program body
  ******************************************************************************
  * @attention
  *
  * Copyright (c) 2026 STMicroelectronics.
  * All rights reserved.
  *
  * This software is licensed under terms that can be found in the LICENSE file
  * in the root directory of this software component.
  * If no LICENSE file comes with this software, it is provided AS-IS.
  *
  ******************************************************************************
  */
/* USER CODE END Header */
/* Includes ------------------------------------------------------------------*/
#include "main.h"
#include "usb_device.h"
#include "usbd_cdc_if.h"

/* Private includes ----------------------------------------------------------*/
/* USER CODE BEGIN Includes */
#include <stdio.h>
#include <string.h>
#include "vl53l8cx_api.h"

/* USER CODE END Includes */

/* Private typedef -----------------------------------------------------------*/
/* USER CODE BEGIN PTD */

/* USER CODE END PTD */

/* Private define ------------------------------------------------------------*/
/* USER CODE BEGIN PD */
#define VL53L8CX_RANGING_FREQUENCY_HZ 15U
#define VL53L8CX_DEBUG_OUTPUT 0U
/* USER CODE END PD */

/* Private macro -------------------------------------------------------------*/
/* USER CODE BEGIN PM */

/* USER CODE END PM */

/* Private variables ---------------------------------------------------------*/
I2C_HandleTypeDef hi2c1;

SPI_HandleTypeDef hspi2;

UART_HandleTypeDef huart3;

/* USER CODE BEGIN PV */
static VL53L8CX_Configuration vl53l8cx;
static VL53L8CX_ResultsData ranging_results;
static volatile uint8_t vl53l8cx_interrupt_pending;
static volatile uint32_t vl53l8cx_interrupt_timestamp_ms;
static uint8_t ranging_report_buffer[APP_TX_DATA_SIZE];
static uint8_t usb_report_buffer[APP_TX_DATA_SIZE];
extern USBD_HandleTypeDef hUsbDeviceFS;

/* USER CODE END PV */

/* Private function prototypes -----------------------------------------------*/
void SystemClock_Config(void);
static void MX_GPIO_Init(void);
static void MX_I2C1_Init(void);
static void MX_SPI2_Init(void);
static void MX_USART3_UART_Init(void);
/* USER CODE BEGIN PFP */
static void VL53L8CX_FatalError(const char *operation, uint8_t status);
static void VL53L8CX_Log(const char *message);
static void VL53L8CX_InitCycleCounter(void);
static uint32_t VL53L8CX_ElapsedMicroseconds(uint32_t start_cycles);
#if VL53L8CX_DEBUG_OUTPUT
static void VL53L8CX_LogProbe(uint8_t status, uint8_t is_alive);
#endif
static void VL53L8CX_ReportResults(uint8_t resolution,
                                   uint32_t timestamp_ms,
                                   uint32_t read_duration_us);

/* USER CODE END PFP */

/* Private user code ---------------------------------------------------------*/
/* USER CODE BEGIN 0 */

/* USER CODE END 0 */

/**
  * @brief  The application entry point.
  * @retval int
  */
int main(void)
{

  /* USER CODE BEGIN 1 */

  /* USER CODE END 1 */

  /* MCU Configuration--------------------------------------------------------*/

  /* Reset of all peripherals, Initializes the Flash interface and the Systick. */
  HAL_Init();

  /* USER CODE BEGIN Init */

  /* USER CODE END Init */

  /* Configure the system clock */
  SystemClock_Config();
  VL53L8CX_InitCycleCounter();

  /* USER CODE BEGIN SysInit */

  /* USER CODE END SysInit */

  /* Initialize all configured peripherals */
  MX_GPIO_Init();
  MX_I2C1_Init();
  MX_SPI2_Init();
  MX_USART3_UART_Init();
  MX_USB_DEVICE_Init();
  /* USER CODE BEGIN 2 */
  uint8_t is_alive = 0U;
  uint8_t resolution = 0U;
  uint8_t status;
  vl53l8cx.platform.address = VL53L8CX_DEFAULT_I2C_ADDRESS;

#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("boot,peripherals_initialized\r\n");
  VL53L8CX_Log("sensor,probe,start,addr7=0x29\r\n");
#endif

  status = vl53l8cx_is_alive(&vl53l8cx, &is_alive);
  
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_LogProbe(status, is_alive);
#endif
  if ((status != VL53L8CX_STATUS_OK) || (is_alive == 0U))
  {
    VL53L8CX_FatalError("sensor not detected", status);
  }

#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,init,start\r\n");
#endif
  status = vl53l8cx_init(&vl53l8cx);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("initialization failed", status);
  }
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,init,ok\r\n");
#endif

  status = vl53l8cx_set_resolution(&vl53l8cx, VL53L8CX_RESOLUTION_8X8);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("setting resolution failed", status);
  }
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,resolution,8x8,ok\r\n");
#endif

  status = vl53l8cx_set_ranging_frequency_hz(&vl53l8cx, VL53L8CX_RANGING_FREQUENCY_HZ);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("setting frequency failed", status);
  }
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,frequency,15hz,ok\r\n");
#endif

  status = vl53l8cx_set_ranging_mode(&vl53l8cx, VL53L8CX_RANGING_MODE_CONTINUOUS);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("setting ranging mode failed", status);
  }
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,mode,continuous,ok\r\n");
#endif

  status = vl53l8cx_get_resolution(&vl53l8cx, &resolution);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("getting resolution failed", status);
  }

  status = vl53l8cx_start_ranging(&vl53l8cx);
  if (status != VL53L8CX_STATUS_OK)
  {
    VL53L8CX_FatalError("starting ranging failed", status);
  }
#if VL53L8CX_DEBUG_OUTPUT
  VL53L8CX_Log("sensor,ranging,started\r\n");
#endif

  /* USER CODE END 2 */

  /* Infinite loop */
  /* USER CODE BEGIN WHILE */
  while (1)
  {
    /* USER CODE END WHILE */

    /* USER CODE BEGIN 3 */
    uint8_t data_ready;
    uint32_t measurement_timestamp_ms;
    __disable_irq();
    data_ready = vl53l8cx_interrupt_pending;
    measurement_timestamp_ms = vl53l8cx_interrupt_timestamp_ms;
    vl53l8cx_interrupt_pending = 0U;
    __enable_irq();

    if (data_ready != 0U)
    {
      uint32_t read_start_cycles = DWT->CYCCNT;
      status = vl53l8cx_get_ranging_data(&vl53l8cx, &ranging_results);
      uint32_t read_duration_us = VL53L8CX_ElapsedMicroseconds(read_start_cycles);
      if ((status != VL53L8CX_STATUS_OK) &&
          (status != VL53L8CX_STATUS_CORRUPTED_FRAME))
      {
        VL53L8CX_FatalError("reading ranging data failed", status);
      }
      else if (status == VL53L8CX_STATUS_OK)
      {
        VL53L8CX_ReportResults(resolution, measurement_timestamp_ms,
                               read_duration_us);
      }
    }
    else
    {
      HAL_Delay(1U);
    }

  }
  /* USER CODE END 3 */
}

/**
  * @brief System Clock Configuration
  * @retval None
  */
void SystemClock_Config(void)
{
  RCC_OscInitTypeDef RCC_OscInitStruct = {0};
  RCC_ClkInitTypeDef RCC_ClkInitStruct = {0};

  /** Configure the main internal regulator output voltage
  */
  __HAL_RCC_PWR_CLK_ENABLE();
  __HAL_PWR_VOLTAGESCALING_CONFIG(PWR_REGULATOR_VOLTAGE_SCALE1);

  /** Initializes the RCC Oscillators according to the specified parameters
  * in the RCC_OscInitTypeDef structure.
  */
  RCC_OscInitStruct.OscillatorType = RCC_OSCILLATORTYPE_HSI|RCC_OSCILLATORTYPE_HSE;
  RCC_OscInitStruct.HSEState = RCC_HSE_ON;
  RCC_OscInitStruct.HSIState = RCC_HSI_ON;
  RCC_OscInitStruct.HSICalibrationValue = RCC_HSICALIBRATION_DEFAULT;
  RCC_OscInitStruct.PLL.PLLState = RCC_PLL_ON;
  RCC_OscInitStruct.PLL.PLLSource = RCC_PLLSOURCE_HSE;
  RCC_OscInitStruct.PLL.PLLM = 12;
  RCC_OscInitStruct.PLL.PLLN = 240;
  RCC_OscInitStruct.PLL.PLLP = RCC_PLLP_DIV2;
  RCC_OscInitStruct.PLL.PLLQ = 5;
  if (HAL_RCC_OscConfig(&RCC_OscInitStruct) != HAL_OK)
  {
    Error_Handler();
  }

  /** Initializes the CPU, AHB and APB buses clocks
  */
  RCC_ClkInitStruct.ClockType = RCC_CLOCKTYPE_HCLK|RCC_CLOCKTYPE_SYSCLK
                              |RCC_CLOCKTYPE_PCLK1|RCC_CLOCKTYPE_PCLK2;
  RCC_ClkInitStruct.SYSCLKSource = RCC_SYSCLKSOURCE_PLLCLK;
  RCC_ClkInitStruct.AHBCLKDivider = RCC_SYSCLK_DIV1;
  RCC_ClkInitStruct.APB1CLKDivider = RCC_HCLK_DIV4;
  RCC_ClkInitStruct.APB2CLKDivider = RCC_HCLK_DIV2;

  if (HAL_RCC_ClockConfig(&RCC_ClkInitStruct, FLASH_LATENCY_3) != HAL_OK)
  {
    Error_Handler();
  }
}

/**
  * @brief I2C1 Initialization Function
  * @param None
  * @retval None
  */
static void MX_I2C1_Init(void)
{

  /* USER CODE BEGIN I2C1_Init 0 */

  /* USER CODE END I2C1_Init 0 */

  /* USER CODE BEGIN I2C1_Init 1 */

  /* USER CODE END I2C1_Init 1 */
  hi2c1.Instance = I2C1;
  hi2c1.Init.ClockSpeed = 400000;
  hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
  hi2c1.Init.OwnAddress1 = 0;
  hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
  hi2c1.Init.DualAddressMode = I2C_DUALADDRESS_DISABLE;
  hi2c1.Init.OwnAddress2 = 0;
  hi2c1.Init.GeneralCallMode = I2C_GENERALCALL_DISABLE;
  hi2c1.Init.NoStretchMode = I2C_NOSTRETCH_DISABLE;
  if (HAL_I2C_Init(&hi2c1) != HAL_OK)
  {
    Error_Handler();
  }
  /* USER CODE BEGIN I2C1_Init 2 */

  /* USER CODE END I2C1_Init 2 */

}

/**
  * @brief SPI2 Initialization Function
  * @param None
  * @retval None
  */
static void MX_SPI2_Init(void)
{

  /* USER CODE BEGIN SPI2_Init 0 */

  /* USER CODE END SPI2_Init 0 */

  /* USER CODE BEGIN SPI2_Init 1 */

  /* USER CODE END SPI2_Init 1 */
  /* SPI2 parameter configuration*/
  hspi2.Instance = SPI2;
  hspi2.Init.Mode = SPI_MODE_MASTER;
  hspi2.Init.Direction = SPI_DIRECTION_2LINES;
  hspi2.Init.DataSize = SPI_DATASIZE_8BIT;
  hspi2.Init.CLKPolarity = SPI_POLARITY_LOW;
  hspi2.Init.CLKPhase = SPI_PHASE_1EDGE;
  hspi2.Init.NSS = SPI_NSS_SOFT;
  hspi2.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_2;
  hspi2.Init.FirstBit = SPI_FIRSTBIT_MSB;
  hspi2.Init.TIMode = SPI_TIMODE_DISABLE;
  hspi2.Init.CRCCalculation = SPI_CRCCALCULATION_DISABLE;
  hspi2.Init.CRCPolynomial = 10;
  if (HAL_SPI_Init(&hspi2) != HAL_OK)
  {
    Error_Handler();
  }
  /* USER CODE BEGIN SPI2_Init 2 */

  /* USER CODE END SPI2_Init 2 */

}

/**
  * @brief USART3 Initialization Function
  * @param None
  * @retval None
  */
static void MX_USART3_UART_Init(void)
{

  /* USER CODE BEGIN USART3_Init 0 */

  /* USER CODE END USART3_Init 0 */

  /* USER CODE BEGIN USART3_Init 1 */

  /* USER CODE END USART3_Init 1 */
  huart3.Instance = USART3;
  huart3.Init.BaudRate = 230400;
  huart3.Init.WordLength = UART_WORDLENGTH_8B;
  huart3.Init.StopBits = UART_STOPBITS_1;
  huart3.Init.Parity = UART_PARITY_NONE;
  huart3.Init.Mode = UART_MODE_TX_RX;
  huart3.Init.HwFlowCtl = UART_HWCONTROL_NONE;
  huart3.Init.OverSampling = UART_OVERSAMPLING_16;
  if (HAL_UART_Init(&huart3) != HAL_OK)
  {
    Error_Handler();
  }
  /* USER CODE BEGIN USART3_Init 2 */

  /* USER CODE END USART3_Init 2 */

}

/**
  * @brief GPIO Initialization Function
  * @param None
  * @retval None
  */
static void MX_GPIO_Init(void)
{
  GPIO_InitTypeDef GPIO_InitStruct = {0};
  /* USER CODE BEGIN MX_GPIO_Init_1 */

  /* USER CODE END MX_GPIO_Init_1 */

  /* GPIO Ports Clock Enable */
  __HAL_RCC_GPIOH_CLK_ENABLE();
  __HAL_RCC_GPIOC_CLK_ENABLE();
  __HAL_RCC_GPIOB_CLK_ENABLE();
  __HAL_RCC_GPIOA_CLK_ENABLE();

  /*Configure GPIO pin Output Level */
  HAL_GPIO_WritePin(SPI2_CS_GPIO_Port, SPI2_CS_Pin, GPIO_PIN_RESET);

  /*Configure GPIO pin : SPI2_CS_Pin */
  GPIO_InitStruct.Pin = SPI2_CS_Pin;
  GPIO_InitStruct.Mode = GPIO_MODE_OUTPUT_PP;
  GPIO_InitStruct.Pull = GPIO_NOPULL;
  GPIO_InitStruct.Speed = GPIO_SPEED_FREQ_LOW;
  HAL_GPIO_Init(SPI2_CS_GPIO_Port, &GPIO_InitStruct);

  /*Configure GPIO pin : GPIO_5_Pin */
  GPIO_InitStruct.Pin = GPIO_5_Pin;
  GPIO_InitStruct.Mode = GPIO_MODE_IT_FALLING;
  GPIO_InitStruct.Pull = GPIO_NOPULL;
  HAL_GPIO_Init(GPIO_5_GPIO_Port, &GPIO_InitStruct);

  /* USER CODE BEGIN MX_GPIO_Init_2 */
  HAL_NVIC_SetPriority(EXTI9_5_IRQn, 5, 0);
  HAL_NVIC_EnableIRQ(EXTI9_5_IRQn);

  /* USER CODE END MX_GPIO_Init_2 */
}

/* USER CODE BEGIN 4 */
static void VL53L8CX_FatalError(const char *operation, uint8_t status)
{
  char message[96];
  int length = snprintf(message, sizeof(message),
                        "VL53L8CX %s (status %u)\r\n",
                        operation, (unsigned int)status);
  if ((length <= 0) || ((size_t)length >= sizeof(message)))
  {
    Error_Handler();
  }
  VL53L8CX_Log(message);

  while (1)
  {
    HAL_Delay(10U);
  }
}

static void VL53L8CX_InitCycleCounter(void)
{
  CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
  DWT->CYCCNT = 0U;
  DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
}

static uint32_t VL53L8CX_ElapsedMicroseconds(uint32_t start_cycles)
{
  if (SystemCoreClock == 0U)
  {
    Error_Handler();
  }

  uint32_t elapsed_cycles = DWT->CYCCNT - start_cycles;
  return (uint32_t)(((uint64_t)elapsed_cycles * 1000000ULL) / SystemCoreClock);
}

static void VL53L8CX_Log(const char *message)
{
  size_t length = strlen(message);
  if ((length > UINT16_MAX) ||
      (HAL_UART_Transmit(&huart3, (uint8_t *)message, (uint16_t)length,
                         1000U) != HAL_OK))
  {
    Error_Handler();
  }
}

#if VL53L8CX_DEBUG_OUTPUT
static void VL53L8CX_LogProbe(uint8_t status, uint8_t is_alive)
{
  char message[48];
  int length = snprintf(message, sizeof(message),
                        "sensor,probe,status=%u,alive=%u\r\n",
                        (unsigned int)status, (unsigned int)is_alive);
  if ((length <= 0) || ((size_t)length >= sizeof(message)))
  {
    Error_Handler();
  }
  VL53L8CX_Log(message);
}
#endif

static void VL53L8CX_ReportResults(uint8_t resolution,
                                   uint32_t timestamp_ms,
                                   uint32_t read_duration_us)
{
  static uint32_t previous_timestamp_ms;
  static uint8_t has_previous_timestamp;
  USBD_CDC_HandleTypeDef *cdc;
  uint16_t report_length;
  uint8_t found_target = 0U;
  uint32_t interval_ms = has_previous_timestamp
                          ? timestamp_ms - previous_timestamp_ms
                          : 0U;
  int length;

  previous_timestamp_ms = timestamp_ms;
  has_previous_timestamp = 1U;

  length = snprintf((char *)ranging_report_buffer, sizeof(ranging_report_buffer),
                    "frame,%lu,%lu,%lu\r\n",
                    (unsigned long)timestamp_ms, (unsigned long)interval_ms,
                    (unsigned long)read_duration_us);
  if ((length < 0) || ((size_t)length >= sizeof(ranging_report_buffer)))
  {
    Error_Handler();
  }
  report_length = (uint16_t)length;

  size_t remaining = sizeof(ranging_report_buffer) - report_length;
  length = snprintf((char *)&ranging_report_buffer[report_length], remaining,
                    "zone,distance_mm,status\r\n");
  if ((length < 0) || ((size_t)length >= remaining))
  {
    Error_Handler();
  }
  report_length = (uint16_t)(report_length + (uint16_t)length);

  for (uint8_t zone = 0U; zone < resolution; zone++)
  {
    if (ranging_results.nb_target_detected[zone] > 0U)
    {
      uint8_t target = (uint8_t)(VL53L8CX_NB_TARGET_PER_ZONE * zone);
      size_t remaining = sizeof(ranging_report_buffer) - report_length;
      length = snprintf((char *)&ranging_report_buffer[report_length], remaining,
                        "%u,%d,%u\r\n",
                        (unsigned int)zone,
                        (int)ranging_results.distance_mm[target],
                        (unsigned int)ranging_results.target_status[target]);
      if ((length < 0) || ((size_t)length >= remaining))
      {
        Error_Handler();
      }
      report_length = (uint16_t)(report_length + (uint16_t)length);
      found_target = 1U;
    }
  }

  if (found_target == 0U)
  {
    static const uint8_t no_target_message[] = "none\r\n";
    size_t remaining = sizeof(ranging_report_buffer) - report_length;
    if (sizeof(no_target_message) > remaining)
    {
      Error_Handler();
    }
    memcpy(&ranging_report_buffer[report_length], no_target_message,
           sizeof(no_target_message) - 1U);
    report_length = (uint16_t)(report_length + sizeof(no_target_message) - 1U);
  }

  if ((hUsbDeviceFS.dev_state == USBD_STATE_CONFIGURED) &&
      (hUsbDeviceFS.pClassData != NULL))
  {
    cdc = (USBD_CDC_HandleTypeDef *)hUsbDeviceFS.pClassData;
    if (cdc->TxState == 0U)
    {
      memcpy(usb_report_buffer, ranging_report_buffer, report_length);
      if (CDC_Transmit_FS(usb_report_buffer, report_length) != USBD_OK)
      {
        static const uint8_t usb_error[] = "USB CDC transmit failed\r\n";
        if (HAL_UART_Transmit(&huart3, (uint8_t *)usb_error,
                              sizeof(usb_error) - 1U, 1000U) != HAL_OK)
        {
          Error_Handler();
        }
      }
    }
  }
  else if (HAL_UART_Transmit(&huart3, ranging_report_buffer, report_length,
                             1000U) != HAL_OK)
  {
    Error_Handler();
  }
}

void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin)
{
  if (GPIO_Pin == GPIO_5_Pin)
  {
    vl53l8cx_interrupt_timestamp_ms = HAL_GetTick();
    vl53l8cx_interrupt_pending = 1U;
  }
}

/* USER CODE END 4 */

/**
  * @brief  This function is executed in case of error occurrence.
  * @retval None
  */
void Error_Handler(void)
{
  /* USER CODE BEGIN Error_Handler_Debug */
  /* User can add his own implementation to report the HAL error return state */
  __disable_irq();
  while (1)
  {
  }
  /* USER CODE END Error_Handler_Debug */
}
#ifdef USE_FULL_ASSERT
/**
  * @brief  Reports the name of the source file and the source line number
  *         where the assert_param error has occurred.
  * @param  file: pointer to the source file name
  * @param  line: assert_param error line source number
  * @retval None
  */
void assert_failed(uint8_t *file, uint32_t line)
{
  /* USER CODE BEGIN 6 */
  /* User can add his own implementation to report the file name and line number,
     ex: printf("Wrong parameters value: file %s on line %d\r\n", file, line) */
  /* USER CODE END 6 */
}
#endif /* USE_FULL_ASSERT */
