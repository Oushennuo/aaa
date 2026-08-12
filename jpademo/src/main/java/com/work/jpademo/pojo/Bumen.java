package com.work.jpademo.pojo;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import javax.persistence.Entity;
import javax.persistence.GeneratedValue;
import javax.persistence.GenerationType;
import javax.persistence.Id;

@Entity
@Data
@AllArgsConstructor
@NoArgsConstructor
public class Bumen {
    @Id
    @GeneratedValue(strategy= GenerationType.IDENTITY)
    private Integer did;
    private String dname;
    private String daddr;
    private Integer dnum;
}
