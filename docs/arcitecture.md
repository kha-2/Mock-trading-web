
# System Architecture

## 1. Overview

MockTrade는 Client, Server, Database로 구성된 
3-Tier Architecture 기반의 모의 주식 거래 웹 서비스이다.

## 2. Architecture Diagram

```mermaid
flowchart TD
    subgraph Client["Frontend"]
        A["Browser - HTML / CSS / JavaScript"]
    end

    subgraph Server["Backend - Python / Flask"]
        B["REST API / Routing"]
        C["Authentication"]
        D["Stock Service"]
        E["Trading Service"]
        F["Portfolio Service"]
        G["Admin Service"]
        H["Market Simulator"]
        B --> C & D & E & F & G
    end

    subgraph Database["Database"]
        I[("MySQL")]
    end

    A <-->|HTTP / JSON| B
    C & D & E & F & G <--> I
    H -->|10초마다 주가 갱신| I
```

## 3. Components

| Component | Description |
|---|---|
| Frontend | 사용자 화면 및 입력 처리 |
| REST API | HTTP 요청 및 응답 처리 |
| Authentication | 회원가입, 로그인 및 인증 |
| Stock Service | 종목 및 시세 조회 |
| Trading Service | 매수, 매도 및 주문 관리 |
| Portfolio Service | 사용자 자산 및 수익률 관리 |
| Admin Service | 관리자 기능 및 권한 관리 |
| Market Simulator | 가상 주가 변동 및 시세 갱신 |
| Database | 사용자, 주식, 계좌 및 거래 데이터 저장 |

## 4. Technology Stack

- Frontend: HTML, CSS, JavaScript
- Backend: Python, Flask
- Database: MySQL
- Communication: HTTP, REST API, JSON
- Infrastructure: Docker, Nginx (추후 적용)
