import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.DisplayName;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
@DisplayName("Integration Test Suite CLASS")
class IntegrationTest_2 {

    @Autowired
    private MockMvc mockMvc;

    @Test
    @DisplayName("Should get all entities via REST endpoint")
    void testGetAllEntities() throws Exception {
        mockMvc.perform(get("/api/v1/entities"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.data").isArray());
    }

    @Test
    @DisplayName("Should create entity via REST endpoint")
    void testCreateEntity() throws Exception {
        mockMvc.perform(post("/api/v1/entities")
                .contentType("application/json")
                .content("{\"name\": \"Test Entity\", \"status\": \"ACTIVE\"}"))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.id").exists());
    }

    @Test
    @DisplayName("Should get entity by id via REST endpoint")
    void testGetEntityById() throws Exception {
        mockMvc.perform(get("/api/v1/entities/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1));
    }

    @Test
    @DisplayName("Should update entity via REST endpoint")
    void testUpdateEntity() throws Exception {
        mockMvc.perform(put("/api/v1/entities/1")
                .contentType("application/json")
                .content("{\"name\": \"Updated Entity\", \"status\": \"ACTIVE\"}"))
                .andExpect(status().isOk());
    }

    @Test
    @DisplayName("Should delete entity via REST endpoint")
    void testDeleteEntity() throws Exception {
        mockMvc.perform(delete("/api/v1/entities/1"))
                .andExpect(status().isNoContent());
    }
}